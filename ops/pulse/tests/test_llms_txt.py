"""
ops/pulse/tests/test_llms_txt.py
--------------------------------
Suite determinista offline para el Cimiento GEO Técnico (Hito 9.5c / ADR-036 / INV-PULSE-14):
- Generación y tamaño de `static/llms.txt` (< 12 KB) y `static/llms-full.txt`.
- Solo verticales `executive_b2b` y `ai_systems` (+ mención secundaria breve a Open Lab).
- Embargo estricto `INV-AUTO-6`: cero fugas de `helix`, `pack-sdd`, `suite-sdd`,
  `pack-obs` pre-9 Dic, `reading` pre-17 Dic, `suite-03` pre-30 Nov o `mega-bundle` pre-3 Dic.
- Cero PII y cero métricas absolutas privadas (`INV-PULSE-2` / `INV-PULSE-13`).
- Validación de `static/robots.txt`, JSON-LD `SoftwareApplication` en fichas `/apps/`
  y telemetría `transport_type: 'beacon'` + normalización AI en `extend_footer.html`.
"""

from __future__ import annotations

import json
import re
import subprocess
from datetime import date
from pathlib import Path
from typing import Any, Dict

import yaml

from ops.pulse.build_llms_txt import MAX_LLMS_TXT_BYTES, generate_llms_files


ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent


def test_llms_txt_generation_size_and_embargo_pre_dec9(tmp_path: Path) -> None:
    """Verifica < 12 KB, verticales permitidas y cero fugas de embargo a fecha 2026-11-29."""
    out_llms = tmp_path / "llms.txt"
    out_full = tmp_path / "llms-full.txt"

    summary = generate_llms_files(
        out_llms_path=out_llms,
        out_llms_full_path=out_full,
        today=date(2026, 11, 29),
    )

    assert out_llms.is_file()
    assert out_full.is_file()
    assert summary["llms_txt_bytes"] < MAX_LLMS_TXT_BYTES
    assert out_llms.stat().st_size < MAX_LLMS_TXT_BYTES

    llms_text = out_llms.read_text(encoding="utf-8")
    full_text = out_full.read_text(encoding="utf-8")

    # Estructura mínima llms.txt (llmstxt.org)
    assert llms_text.startswith("# Datalaria\n")
    assert "## Executive B2B" in llms_text
    assert "## AI Systems" in llms_text
    assert "## Open Lab (Secondary)" in llms_text
    assert "https://datalaria.com/llms-full.txt" in llms_text

    # Activos publicados esperados de executive_b2b y ai_systems
    for expected in (
        "https://datalaria.com/en/apps/obs-management/",
        "https://datalaria.com/en/apps/pulse/",
        "https://datalaria.com/en/resources/#suite-01",
        "https://datalaria.com/en/resources/#pack-pulse",
    ):
        assert expected in llms_text
        assert expected in full_text

    # Embargo estricto INV-AUTO-6 pre-2026-12-09 / pre-2026-12-17 / pre-2027-01-12
    forbidden_substrings = (
        "/apps/helix",
        "Datalaria Helix",
        "helix-part",
        "pack-sdd",
        "suite-sdd",
        "pack-obs",
        "obs_part8",
        "obs_parte8",
        "/apps/reading",
        "Reader Arcade",
        "Lector Arcade",
        "#suite-03",
        "#mega-bundle",
        "proj_ops",
        "altana_ai",
    )
    combined_lower = (llms_text + "\n" + full_text).lower()
    for token in forbidden_substrings:
        assert token.lower() not in combined_lower, f"Fuga de activo embargado detectada: {token}"


def test_llms_txt_zero_pii_and_zero_private_metrics(tmp_path: Path) -> None:
    """INV-PULSE-2 / INV-PULSE-13: Cero PII (emails) y cero métricas absolutas privadas."""
    out_llms = tmp_path / "llms.txt"
    out_full = tmp_path / "llms-full.txt"

    generate_llms_files(
        out_llms_path=out_llms,
        out_llms_full_path=out_full,
        today=date(2026, 11, 29),
    )

    combined = out_llms.read_text(encoding="utf-8") + "\n" + out_full.read_text(encoding="utf-8")

    # Cero emails PII
    emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", combined)
    assert not emails, f"PII/emails detectados en llms output: {emails}"

    # Cero claves o etiquetas de métricas absolutas privadas
    for secret_tok in (
        "ga4_views_30d",
        "ga4_users_30d",
        "gsc_impressions_30d",
        "gsc_clicks_30d",
        "metrics_absolute",
        "gsc_top_queries",
        "service_role",
        "revenue_metrics",
        "executive_state",
        "dalaez1",
    ):
        assert secret_tok not in combined.lower()


def test_llms_txt_embargo_respects_status_even_after_date(tmp_path: Path) -> None:
    """Verifica en fixtures sintéticos que status coming/incubating/draft bloquea aunque date <= today."""
    apps_dir = tmp_path / "apps"
    apps_dir.mkdir()
    (apps_dir / "obs-management.yaml").write_text(
        yaml.safe_dump({
            "slug": "obs-management",
            "order": 10,
            "brand_vertical": "executive_b2b",
            "status": "live",
            "launch_date": "2026-05-17",
            "current_version": "v2.0.0",
            "app_url": "/apps/obs-management/",
            "title": {"en": "Agentic Radar", "es": "Radar"},
            "tagline": {"en": "Supply chain risk radar.", "es": "Radar."},
        }),
        encoding="utf-8",
    )
    (apps_dir / "helix.yaml").write_text(
        yaml.safe_dump({
            "slug": "helix",
            "order": 12,
            "brand_vertical": "ai_systems",
            "status": "incubating",
            "launch_date": "2027-01-12",
            "current_version": "v1.0.0",
            "app_url": "/apps/helix/",
            "title": {"en": "Datalaria Helix", "es": "Datalaria Helix"},
            "tagline": {"en": "SDD OS.", "es": "SDD OS."},
        }),
        encoding="utf-8",
    )
    (apps_dir / "reading.yaml").write_text(
        yaml.safe_dump({
            "slug": "reading",
            "order": 75,
            "brand_vertical": "open_lab",
            "status": "active",
            "launch_date": "2026-12-17",
            "current_version": "v1.1.0",
            "app_url": "/apps/reading/",
            "title": {"en": "Reader Arcade", "es": "Lector Arcade"},
            "tagline": {"en": "Kids literacy.", "es": "Lectura."},
        }),
        encoding="utf-8",
    )

    kits_path = tmp_path / "kits.yaml"
    kits_path.write_text(
        yaml.safe_dump({
            "kits": [
                {
                    "id": "pack-obs",
                    "slug": "pack-obs-iec62402-ltb",
                    "topic": "operaciones",
                    "status": "coming",
                    "publish_date": "2026-12-09",
                    "price": "19€",
                    "title_en": "IEC 62402 Obsolescence Kit",
                    "description_en": "BOM risk simulator.",
                },
                {
                    "id": "pack-pulse",
                    "slug": "pack-pulse",
                    "topic": "software",
                    "status": "available",
                    "publish_date": "2026-11-18",
                    "price": "19€",
                    "title_en": "Datalaria Pulse Kit",
                    "description_en": "Content Ops kit.",
                },
            ]
        }),
        encoding="utf-8",
    )

    index_path = tmp_path / "index.json"
    index_path.write_text(
        json.dumps([
            {
                "id": "obs_parte1_intro",
                "slug": "obs_parte1_intro",
                "asset_type": "post",
                "status": "published",
                "visibility": "public",
                "publish_date": "2026-04-11",
                "category": "Estrategia y Operaciones",
                "title_en": "Obsolescence Intro",
                "brief_en": "Supply chain risk.",
                "url_en": "/en/posts/obs_part1_intro/",
                "url_es": "/es/posts/obs_parte1_intro/",
            },
            {
                "id": "obs_future_draft",
                "slug": "obs_future_draft",
                "asset_type": "post",
                "status": "draft",
                "visibility": "public",
                "publish_date": "2026-11-01",
                "category": "Estrategia y Operaciones",
                "title_en": "Secret Draft Post",
                "brief_en": "Must never leak.",
                "url_en": "/en/posts/secret-draft/",
                "url_es": "/es/posts/secret-draft/",
            },
        ]),
        encoding="utf-8",
    )

    out_llms = tmp_path / "llms.txt"
    out_full = tmp_path / "llms-full.txt"

    # Incluso el 2026-12-10, pack-obs con status='coming' sigue bloqueado hasta que se active
    generate_llms_files(
        index_path=index_path,
        apps_dir=apps_dir,
        kits_path=kits_path,
        out_llms_path=out_llms,
        out_llms_full_path=out_full,
        today=date(2026, 12, 10),
    )
    txt = out_llms.read_text(encoding="utf-8")
    assert "Agentic Radar" in txt
    assert "Datalaria Pulse Kit" in txt
    assert "pack-obs" not in txt
    assert "Datalaria Helix" not in txt
    assert "Reader Arcade" not in txt
    assert "Secret Draft Post" not in txt


def test_static_robots_txt_and_footer_beacon_contract() -> None:
    """Valida directivas de static/robots.txt y beacon/AI referrers en extend_footer.html."""
    robots_path = ROOT_DIR / "static" / "robots.txt"
    assert robots_path.is_file(), "Falta static/robots.txt"
    robots = robots_path.read_text(encoding="utf-8")

    for bot in ("OAI-SearchBot", "PerplexityBot", "Claude-SearchBot", "Google-Extended", "Googlebot"):
        assert f"User-agent: {bot}" in robots
    assert "Disallow: /downloads/" in robots
    assert "Sitemap: https://datalaria.com/sitemap.xml" in robots
    assert "# LLMs: https://datalaria.com/llms.txt" in robots

    footer_path = ROOT_DIR / "layouts" / "partials" / "extend_footer.html"
    footer_html = footer_path.read_text(encoding="utf-8")
    assert "transport_type: 'beacon'" in footer_html
    for ai_domain in ("chatgpt.com", "perplexity.ai", "claude.ai", "gemini.google.com"):
        assert ai_domain in footer_html
    assert "requestIdleCallback" in footer_html


def test_hugo_build_renders_software_application_jsonld_and_robots(tmp_path: Path) -> None:
    """Compila Hugo y valida JSON-LD SoftwareApplication en /apps/* y robots.txt/llms.txt en salida."""
    out_dir = tmp_path / "public_geo"
    proc = subprocess.run(
        ["hugo", "-d", str(out_dir), "--quiet"],
        cwd=str(ROOT_DIR),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"hugo build falló: {proc.stderr}\n{proc.stdout}"

    # 1. robots.txt, llms.txt y llms-full.txt presentes en raíz compilada
    built_robots = (out_dir / "robots.txt").read_text(encoding="utf-8")
    assert "OAI-SearchBot" in built_robots
    assert "# LLMs: https://datalaria.com/llms.txt" in built_robots
    assert (out_dir / "llms.txt").is_file()
    assert (out_dir / "llms-full.txt").is_file()

    # 2. JSON-LD SoftwareApplication válido en fichas de apps ES y EN
    expected_cases = [
        (out_dir / "en" / "apps" / "obs-management" / "index.html", "BusinessApplication", "/apps/obs-management/"),
        (out_dir / "es" / "apps" / "pulse" / "index.html", "DeveloperApplication", "/apps/pulse/"),
        (out_dir / "en" / "apps" / "lifeops" / "index.html", "UtilitiesApplication", "/apps/lifeops/"),
    ]
    ld_json_re = re.compile(r'<script\s+type="application/ld\+json">\s*(.*?)\s*</script>', re.DOTALL | re.IGNORECASE)

    for html_path, expected_cat, expected_url_suffix in expected_cases:
        assert html_path.is_file(), f"Falta ficha compilada: {html_path}"
        html = html_path.read_text(encoding="utf-8")
        blocks = ld_json_re.findall(html)
        software_schemas = []
        for raw_json in blocks:
            parsed: Dict[str, Any] = json.loads(raw_json)
            if parsed.get("@type") == "SoftwareApplication":
                software_schemas.append(parsed)

        assert len(software_schemas) == 1, f"Se esperaba 1 SoftwareApplication JSON-LD en {html_path}"
        schema = software_schemas[0]
        assert schema["@context"] == "https://schema.org"
        assert schema["applicationCategory"] == expected_cat
        assert schema["softwareVersion"].startswith("v")
        assert schema["url"].endswith(expected_url_suffix)
        assert schema["offers"]["price"] == "0"
        assert schema["offers"]["priceCurrency"] == "EUR"
