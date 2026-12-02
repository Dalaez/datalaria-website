"""
ops/pulse/tests/test_gsc_sync.py
--------------------------------
Suite offline determinista para la sincronización completa de Google Search Console,
desglose bilingüe ES/EN, fallback desacoplado, canibalización e invariantes de seguridad
(SPEC-APP-PULSE v1.4.0 / INV-PULSE-2, INV-PULSE-6, INV-PULSE-11).
"""

from __future__ import annotations

import json
import re
import subprocess
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Optional

from ops.pulse.impact_analyzer import detect_keyword_cannibalization
from ops.pulse.models import AbsoluteMetrics, GscQueryMetric
from ops.pulse.publish_public import calculate_relative_metrics, compute_trend_30d_pct
from ops.pulse.sync_metrics import (
    _query_gsc_paginated,
    aggregate_gsc_page_query_rows,
    aggregate_gsc_page_rows,
    consolidate_asset_metrics,
    normalize_url_path,
    resolve_gsc_site_url,
)


class _FakeExecute:
    def __init__(self, payload: Dict[str, Any]) -> None:
        self._payload = payload

    def execute(self) -> Dict[str, Any]:
        return self._payload


class _FakeSites:
    def __init__(self, site_urls: List[str]) -> None:
        self._site_urls = site_urls

    def list(self) -> _FakeExecute:
        return _FakeExecute({"siteEntry": [{"siteUrl": u, "permissionLevel": "siteRestrictedUser"} for u in self._site_urls]})


class _FakeSearchAnalytics:
    def __init__(self, pages: List[List[Dict[str, Any]]]) -> None:
        self._pages = pages
        self.calls: List[Dict[str, Any]] = []

    def query(self, siteUrl: str, body: Dict[str, Any]) -> _FakeExecute:
        self.calls.append({"siteUrl": siteUrl, "body": body})
        start_row = int(body.get("startRow", 0))
        page_idx = start_row // max(int(body.get("rowLimit", 5000)), 1)
        rows = self._pages[page_idx] if page_idx < len(self._pages) else []
        return _FakeExecute({"rows": rows})


class _FakeGscService:
    def __init__(self, site_urls: List[str], pages: Optional[List[List[Dict[str, Any]]]] = None) -> None:
        self._sites = _FakeSites(site_urls)
        self._sa = _FakeSearchAnalytics(pages or [[]])

    def sites(self) -> _FakeSites:
        return self._sites

    def searchanalytics(self) -> _FakeSearchAnalytics:
        return self._sa


def test_url_normalization_and_utm_aggregation() -> None:
    """Variantes con ?utm_* y #fragment se normalizan y agregan sin sobreescribir ni perder posición ponderada."""
    assert normalize_url_path("https://datalaria.com/") == "/"
    assert normalize_url_path("https://datalaria.com/es/posts/kantorovich/?utm_source=linkedin#top") == "/es/posts/kantorovich"
    assert normalize_url_path("/en/recursos/#suite-01") == "/en/recursos"

    raw_rows = [
        {"keys": ["https://datalaria.com/en/posts/kantorovich/"], "clicks": 8, "impressions": 200, "position": 6.0},
        {"keys": ["https://datalaria.com/en/posts/kantorovich/?utm_source=x#sec"], "clicks": 2, "impressions": 50, "position": 16.0},
    ]
    agg = aggregate_gsc_page_rows(raw_rows)
    assert "/en/posts/kantorovich" in agg
    entry = agg["/en/posts/kantorovich"]
    assert entry["clicks"] == 10
    assert entry["impressions"] == 250
    assert entry["ctr_pct"] == 4.0
    # Posición ponderada: (6*200 + 16*50) / 250 = 2000 / 250 = 8.0
    assert entry["position"] == 8.0


def test_bilingual_consolidation_weighted_position_and_queries() -> None:
    """Consolida ES y EN manteniendo desglose por idioma, posición ponderada y top queries."""
    assets = [
        {
            "id": "kantorovich",
            "url_es": "/es/posts/kantorovich/",
            "url_en": "/en/posts/kantorovich/",
        }
    ]
    ga4_data = {
        "/es/posts/kantorovich": {"views": 30, "users": 20, "engagement_sec": 400.0, "views_prev": 15},
        "/en/posts/kantorovich": {"views": 70, "users": 60, "engagement_sec": 800.0, "views_prev": 35},
    }
    gsc_data = {
        "/es/posts/kantorovich": {"clicks": 4, "impressions": 500, "ctr_pct": 0.8, "position": 4.0},
        "/en/posts/kantorovich": {"clicks": 16, "impressions": 1500, "ctr_pct": 1.07, "position": 8.0},
    }
    by_page, _ = aggregate_gsc_page_query_rows([
        {"keys": ["https://datalaria.com/en/posts/kantorovich/", "leonid kantorovich"], "clicks": 10, "impressions": 900, "position": 7.0},
        {"keys": ["https://datalaria.com/es/posts/kantorovich/", "kantorovich"], "clicks": 3, "impressions": 300, "position": 4.2},
    ])

    result = consolidate_asset_metrics(assets, ga4_data, gsc_data, by_page, existing_metrics={}, ga4_ok=True, gsc_ok=True)
    m = result["kantorovich"]

    assert m["ga4_views_30d"] == 100
    assert m["ga4_views_es_30d"] == 30
    assert m["ga4_views_en_30d"] == 70
    assert m["ga4_views_prev_30d"] == 50
    assert m["gsc_clicks_30d"] == 20
    assert m["gsc_impressions_30d"] == 2000
    assert m["gsc_clicks_es_30d"] == 4
    assert m["gsc_clicks_en_30d"] == 16
    assert m["gsc_impressions_es_30d"] == 500
    assert m["gsc_impressions_en_30d"] == 1500
    # Posición ponderada: (4*500 + 8*1500) / 2000 = 14000 / 2000 = 7.0 (no 6.0 lineal)
    assert m["gsc_avg_position"] == 7.0
    assert len(m["gsc_top_queries"]) == 2
    assert m["gsc_top_queries"][0]["query"] == "leonid kantorovich"

    # Validación Pydantic v2
    validated = AbsoluteMetrics(**m)
    assert isinstance(validated.gsc_top_queries[0], GscQueryMetric)


def test_decoupled_fallback_preserves_gsc_on_partial_failure() -> None:
    """INV-PULSE-11: Un fallo en GSC NO borra métricas previas de GSC cuando GA4 sí responde."""
    assets = [{"id": "sdd", "url_es": "/es/posts/sdd/", "url_en": "/en/posts/sdd/"}]
    existing = {
        "sdd": {
            "ga4_views_30d": 50,
            "ga4_users_30d": 20,
            "ga4_engagement_sec": 300.0,
            "ga4_views_es_30d": 20,
            "ga4_views_en_30d": 30,
            "ga4_views_prev_30d": 40,
            "gsc_clicks_30d": 25,
            "gsc_impressions_30d": 1200,
            "gsc_ctr_pct": 2.08,
            "gsc_avg_position": 6.4,
            "gsc_clicks_es_30d": 10,
            "gsc_clicks_en_30d": 15,
            "gsc_impressions_es_30d": 400,
            "gsc_impressions_en_30d": 800,
            "gsc_ctr_es_pct": 2.5,
            "gsc_ctr_en_pct": 1.88,
            "gsc_avg_position_es": 5.0,
            "gsc_avg_position_en": 7.1,
            "gsc_top_queries": [{"query": "spec driven development", "lang": "en", "clicks": 12, "impressions": 600, "ctr_pct": 2.0, "position": 6.0}],
        }
    }
    fresh_ga4 = {
        "/es/posts/sdd": {"views": 40, "users": 25, "engagement_sec": 500.0, "views_prev": 20},
        "/en/posts/sdd": {"views": 80, "users": 50, "engagement_sec": 900.0, "views_prev": 30},
    }

    res = consolidate_asset_metrics(
        assets=assets,
        ga4_data=fresh_ga4,
        gsc_data={},
        gsc_by_page={},
        existing_metrics=existing,
        ga4_ok=True,
        gsc_ok=False,
    )
    m = res["sdd"]
    # GA4 actualizado
    assert m["ga4_views_30d"] == 120
    assert m["ga4_views_en_30d"] == 80
    # GSC preservado intacto
    assert m["gsc_clicks_30d"] == 25
    assert m["gsc_impressions_30d"] == 1200
    assert m["gsc_avg_position"] == 6.4
    assert len(m["gsc_top_queries"]) == 1


def test_gsc_site_autodetection_and_pagination() -> None:
    """Verifica auto-detección de propiedad y paginación completa con mocks offline."""
    svc = _FakeGscService(
        site_urls=["https://datalaria.com/", "sc-domain:datalaria.com"],
        pages=[
            [{"keys": [f"https://datalaria.com/en/posts/p{i}/"], "clicks": 1, "impressions": 10, "position": 5.0} for i in range(3)],
            [{"keys": ["https://datalaria.com/en/posts/p3/"], "clicks": 2, "impressions": 20, "position": 4.0}],
        ],
    )
    site = resolve_gsc_site_url(svc)
    assert site == "sc-domain:datalaria.com"

    rows = _query_gsc_paginated(
        svc,
        site,
        date(2026, 10, 20),
        date(2026, 11, 19),
        dimensions=["page"],
        page_size=3,
        max_rows=10,
    )
    assert len(rows) == 4
    assert len(svc.searchanalytics().calls) == 2


def test_trend_30d_gsc_opportunity_and_cannibalization() -> None:
    """Verifica trend_30d_pct real, gsc_opportunity sobre cuartil GSC y detección de canibalización."""
    assert compute_trend_30d_pct(150, 100) == 50.0
    assert compute_trend_30d_pct(20, 0) == 100.0
    assert compute_trend_30d_pct(0, 0) == 0.0
    assert compute_trend_30d_pct(1000, 10) == 500.0
    assert compute_trend_30d_pct(0, 50) == -100.0

    assets = [
        {"id": "p1", "status": "published"},
        {"id": "p2", "status": "published"},
        {"id": "p3", "status": "published"},
        {"id": "p4", "status": "published"},
    ]
    metrics = {
        "p1": {"ga4_views_30d": 100, "ga4_views_prev_30d": 50, "gsc_impressions_30d": 1500, "gsc_avg_position": 8.0, "gsc_ctr_pct": 0.9},
        "p2": {"ga4_views_30d": 40, "ga4_views_prev_30d": 40, "gsc_impressions_30d": 300, "gsc_avg_position": 12.0, "gsc_ctr_pct": 2.0},
        "p3": {"ga4_views_30d": 20, "ga4_views_prev_30d": 10, "gsc_impressions_30d": 100, "gsc_avg_position": 15.0, "gsc_ctr_pct": 3.0},
        "p4": {"ga4_views_30d": 10, "ga4_views_prev_30d": 20, "gsc_impressions_30d": 40, "gsc_avg_position": 18.0, "gsc_ctr_pct": 1.0},
    }
    rel = calculate_relative_metrics(assets, metrics)
    assert rel["p1"].trend_30d_pct == 100.0
    assert rel["p1"].gsc_opportunity is True
    assert rel["p4"].trend_30d_pct == -50.0
    assert rel["p4"].gsc_opportunity is False

    cannib = detect_keyword_cannibalization(
        {
            "by_page": {
                "/es/posts/a": [{"query": "matriz dar", "lang": "es", "impressions": 80, "clicks": 4, "position": 6.5}],
                "/es/posts/b": [{"query": "matriz dar", "lang": "es", "impressions": 45, "clicks": 1, "position": 11.2}],
                "/en/posts/a": [{"query": "matriz dar", "lang": "en", "impressions": 50, "clicks": 2, "position": 9.0}],
            }
        },
        min_impressions=20,
    )
    assert len(cannib) == 1
    assert cannib[0].query == "matriz dar"
    assert cannib[0].lang == "es"
    assert cannib[0].total_impressions == 125
    assert len(cannib[0].competing_urls) == 2


def test_inv_pulse_security_no_queries_or_credentials_in_static() -> None:
    """INV-PULSE-2 / INV-PULSE-6 / INV-PULSE-11: Cero absolutos, queries o credenciales en static/."""
    static_dir = Path("static")
    forbidden_files = [
        p.as_posix()
        for p in static_dir.rglob("*")
        if p.is_file()
        and any(tok in p.name.lower() for tok in ("gsc_queries", "service_account", "impact_report", "metrics.json"))
    ]
    assert not forbidden_files, f"Archivos privados prohibidos en static/: {forbidden_files}"

    pub_path = Path("static/apps/pulse/data/public.json")
    if pub_path.exists():
        pub_data = json.loads(pub_path.read_text(encoding="utf-8"))
        for asset in pub_data.get("assets", []):
            assert asset.get("metrics_absolute") is None
            serialized = json.dumps(asset)
            for forbidden_key in ("gsc_top_queries", "gsc_clicks_30d", "gsc_impressions_30d", "ga4_views_30d"):
                assert forbidden_key not in serialized


def test_cannibalization_excludes_tags_by_default_but_keeps_post_vs_post() -> None:
    """INV-TAX-7 / Hito 7.9: detect_keyword_cannibalization filtra /tags/ por defecto pero conserva post-vs-post."""
    sample = {
        "by_page": {
            "/es/posts/john_von_neumann": [
                {"query": "john von neumann", "lang": "es", "impressions": 422, "clicks": 1, "position": 10.3}
            ],
            "/es/tags/john-von-neumann": [
                {"query": "john von neumann", "lang": "es", "impressions": 15, "clicks": 0, "position": 58.0}
            ],
            "/es/posts/graphrag": [
                {"query": "grafo de conocimiento vs base de datos vectorial", "lang": "es", "impressions": 73, "clicks": 0, "position": 16.8}
            ],
            "/es/posts/pgvector_vs_vectordb": [
                {"query": "grafo de conocimiento vs base de datos vectorial", "lang": "es", "impressions": 24, "clicks": 0, "position": 7.0}
            ],
        }
    }

    filtered = detect_keyword_cannibalization(sample, min_impressions=20)
    assert len(filtered) == 1
    assert filtered[0].query == "grafo de conocimiento vs base de datos vectorial"
    urls = {u["url"] for u in filtered[0].competing_urls}
    assert urls == {"/es/posts/graphrag", "/es/posts/pgvector_vs_vectordb"}

    unfiltered = detect_keyword_cannibalization(
        sample,
        min_impressions=20,
        exclude_non_indexable_taxonomies=False,
    )
    assert len(unfiltered) == 2


def test_inv_tax_7_tags_noindex_follow_and_sitemap_exclusion(tmp_path: Path) -> None:
    """INV-TAX-1 + INV-TAX-7: /tags/ resuelve HTML 200 con noindex,follow y se excluye de sitemap.xml; posts siguen index,follow."""
    out_dir = tmp_path / "public_7_9"
    proc = subprocess.run(
        ["hugo", "-d", str(out_dir), "--quiet"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"hugo build falló: {proc.stderr}\n{proc.stdout}"

    robots_tag_re = re.compile(r'<meta\s+name=["\']robots["\']\s+content=["\']([^"\']+)["\']', re.IGNORECASE)

    # 1. Páginas de tags existen (INV-TAX-1) y emiten exactamente 1 meta robots "noindex, follow"
    tag_pages = [
        out_dir / "es" / "tags" / "john-von-neumann" / "index.html",
        out_dir / "en" / "tags" / "graphext" / "index.html",
        out_dir / "es" / "tags" / "index.html",
        out_dir / "en" / "tags" / "index.html",
    ]
    for page in tag_pages:
        assert page.exists(), f"Falta página de tag obligatoria (INV-TAX-1): {page}"
        html = page.read_text(encoding="utf-8")
        matches = robots_tag_re.findall(html)
        assert matches == ["noindex, follow"], f"Meta robots inesperado en {page}: {matches}"

    # 2. Posts canónicos y categorías mantienen "index, follow" único
    indexable_pages = [
        out_dir / "es" / "posts" / "john_von_neumann" / "index.html",
        out_dir / "en" / "posts" / "kantorovich" / "index.html",
        out_dir / "es" / "categories" / "index.html",
    ]
    for page in indexable_pages:
        assert page.exists(), f"Falta página canónica indexable: {page}"
        html = page.read_text(encoding="utf-8")
        matches = robots_tag_re.findall(html)
        assert matches == ["index, follow"], f"Meta robots inesperado en {page}: {matches}"

    # 3. Sitemaps ES y EN válidos, con xhtml:link alternates, sin /tags/ y con posts canónicos
    ns = {
        "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
        "xhtml": "http://www.w3.org/1999/xhtml",
    }
    for lang, expected_post in [
        ("es", "https://datalaria.com/es/posts/john_von_neumann/"),
        ("en", "https://datalaria.com/en/posts/kantorovich/"),
    ]:
        sm_path = out_dir / lang / "sitemap.xml"
        assert sm_path.exists(), f"Falta sitemap {sm_path}"
        tree = ET.fromstring(sm_path.read_text(encoding="utf-8"))
        locs = [el.text or "" for el in tree.findall(".//sm:url/sm:loc", ns)]
        assert locs, f"Sitemap vacío: {sm_path}"
        tag_locs = [u for u in locs if f"/{lang}/tags/" in u or u.endswith("/tags") or u.endswith("/tags/")]
        assert not tag_locs, f"URLs de /tags/ filtradas al sitemap {lang}: {tag_locs[:5]}"
        assert expected_post in locs, f"Falta post canónico {expected_post} en {sm_path}"
        alternates = tree.findall(".//sm:url/xhtml:link", ns)
        assert alternates, f"Faltan enlaces xhtml:link alternates en {sm_path}"
