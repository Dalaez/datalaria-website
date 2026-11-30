"""
ops/pulse/build_llms_txt.py
---------------------------
Generador determinista del cimiento GEO técnico (`ADR-036` / Hito 9.5c / INV-PULSE-14).

Lee exclusivamente fuentes de catálogo y metadatos públicos/estructurales:
- `data/pulse/private/index.json`
- `data/apps/*.yaml`
- `data/pulse/kits.yaml`

Genera:
- `static/llms.txt` (< 12 KB, resumen curado EN-first con enlaces ES/EN)
- `static/llms-full.txt` (índice técnico ampliado de `executive_b2b` y `ai_systems`)

Guardas obligatorias:
- Solo activos publicados de verticales `executive_b2b` y `ai_systems` (+ mención secundaria breve a Open Lab).
- Embargo estricto `INV-AUTO-6`: excluye todo activo con status en
  (`incubating`, `coming`, `draft`, `scheduled`, `idea`, `review`) o `publish_date`/`launch_date` > fecha actual
  (incluyendo `pack-obs` pre-2026-12-09, `reading` pre-2026-12-17 y `helix`/`pack-sdd`/`suite-sdd` pre-2027-01-19).
- Cero PII y cero métricas absolutas privadas (`INV-PULSE-2` / `INV-PULSE-13`).
"""

from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
INDEX_PRIVATE_PATH = ROOT_DIR / "data" / "pulse" / "private" / "index.json"
APPS_DIR = ROOT_DIR / "data" / "apps"
KITS_PATH = ROOT_DIR / "data" / "pulse" / "kits.yaml"
OUTPUT_LLMS_PATH = ROOT_DIR / "static" / "llms.txt"
OUTPUT_LLMS_FULL_PATH = ROOT_DIR / "static" / "llms-full.txt"

BASE_URL = "https://datalaria.com"
MAX_LLMS_TXT_BYTES = 12 * 1024  # Límite estricto < 12 KB (12,288 bytes)

FORBIDDEN_STATUSES = frozenset({"incubating", "coming", "draft", "scheduled", "idea", "review"})
PUBLISHED_APP_STATUSES = frozenset({"live", "active", "frozen", "beta"})
PUBLISHED_KIT_STATUSES = frozenset({"available"})
PUBLISHED_POST_STATUSES = frozenset({"published"})
EMBARGOED_KIT_IDS = frozenset({"pack-sdd", "suite-sdd"})

_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

# Posts de verticales executive_b2b y ai_systems (fuente determinista alineada con specs/_brand.md)
_EXEC_B2B_POST_IDS = frozenset({
    "happyrobot",
    "nextail",
    "clarity_ai",
    "carto",
    "devo",
    "safety-stock-reorder-point-calculator",
    "operational-control-pmbok-quantitative-framework",
})

_AI_SYSTEMS_POST_IDS = frozenset({
    "sdd_vs_vibe_coding",
    "agentes_ia_operativa_sdd",
    "pgvector_vs_vectordb",
    "graphrag",
    "finetuning_vs_rag",
    "rag_antipatrones",
    "mcp_protocol",
    "prompt_injection",
    "evaluacion_agentes_ia",
    "eu_ai_act",
    "economia_oculta_ia",
    "mlops_para_ingenieros",
    "stack_productividad_2026",
    "autopilot-part10-scriba-pulse-bridge",
})

# Prioridad de curado para llms.txt (< 12 KB)
_CURATED_EXEC_B2B_PRIORITY = (
    "corporate-strategy-mba-quantitative-framework",
    "decision-making-prioritization-quantitative-framework",
    "operational-control-pmbok-quantitative-framework",
    "obs_parte1_intro",
    "obs_parte7_dashboard",
    "obs-part8-ltb-simulator-v2",
    "safety-stock-reorder-point-calculator",
    "matriz-dar-cuantitativa",
    "quantitative-risk-matrix-fmea",
    "business-case-financiero-van-tir",
    "happyrobot",
    "nextail",
    "sop-ingenieria-parte5-agentes_autonomos",
)

_CURATED_AI_SYSTEMS_PRIORITY = (
    "sdd_vs_vibe_coding",
    "agentes_ia_operativa_sdd",
    "pulse-part1",
    "pulse-part4",
    "pgvector_vs_vectordb",
    "graphrag",
    "economia_oculta_ia",
    "evaluacion_agentes_ia",
    "eu_ai_act",
    "ia_agents_part9",
    "prompt_injection",
    "mcp_protocol",
    "rag_antipatrones",
)


def _configure_utf8_stdio() -> None:
    """Garantiza salida UTF-8 en consolas Windows sin errores charmap."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _parse_date(val: Any) -> Optional[date]:
    if not val:
        return None
    if isinstance(val, datetime):
        return val.date()
    if isinstance(val, date):
        return val
    try:
        return datetime.fromisoformat(str(val).strip()[:10]).date()
    except Exception:
        return None


def _clean_text(val: Any, max_len: int = 240) -> str:
    """Normaliza espacios, elimina PII accidental (emails) y acota longitud."""
    if not val:
        return ""
    text = " ".join(str(val).split())
    text = _EMAIL_RE.sub("[redacted]", text)
    if len(text) > max_len:
        text = text[: max_len - 1].rstrip() + "…"
    return text


def _resolve_i18n(field: Any, lang: str = "en") -> str:
    if isinstance(field, dict):
        return _clean_text(field.get(lang) or field.get("en") or field.get("es") or "")
    return _clean_text(field or "")


def _resolve_app_vertical(app_meta: Dict[str, Any]) -> str:
    """Resuelve vertical de marca según data/apps/*.yaml y fallback SPEC-PORTAL §3.1."""
    vertical = str(app_meta.get("brand_vertical") or "").strip()
    if vertical in ("executive_b2b", "ai_systems", "open_lab"):
        return vertical
    slug = str(app_meta.get("slug") or "").strip()
    tier = str(app_meta.get("tier") or "").strip()
    if slug == "obs-management" or (tier == "b2b" and slug not in ("pulse", "helix")):
        return "executive_b2b"
    if slug in ("pulse", "helix"):
        return "ai_systems"
    return "open_lab"


def _resolve_kit_vertical(item: Dict[str, Any]) -> str:
    topic = str(item.get("topic") or "").strip().lower()
    kit_id = str(item.get("id") or "").strip().lower()
    if topic == "software" or kit_id in ("pack-pulse", "pack-sdd", "suite-sdd"):
        return "ai_systems"
    return "executive_b2b"


def _is_embargoed_or_unpublished(
    *,
    status: str,
    pub_date: Optional[date],
    today: date,
    allowed_statuses: frozenset[str],
    visibility: str = "public",
    related_app: Optional[str] = None,
    embargoed_apps: Optional[Set[str]] = None,
    asset_id: str = "",
    slug: str = "",
) -> bool:
    """Aplica guarda estricta INV-AUTO-6 e INV-PULSE-1/9."""
    norm_status = str(status or "").strip().lower()
    if norm_status in FORBIDDEN_STATUSES or norm_status not in allowed_statuses:
        return True
    if str(visibility or "public").strip().lower() != "public":
        return True
    if pub_date is not None and pub_date > today:
        return True

    emb_apps = embargoed_apps or set()
    if related_app and related_app in emb_apps:
        return True
    if slug in emb_apps or asset_id in emb_apps:
        return True
    for inc in emb_apps:
        if slug.startswith(f"{inc}-") or asset_id.startswith(f"{inc}-"):
            return True
    if "helix" in emb_apps and asset_id in EMBARGOED_KIT_IDS:
        return True
    return False


def load_published_apps(
    apps_dir: Path,
    today: date,
) -> Tuple[Dict[str, List[Dict[str, Any]]], Set[str], Set[str]]:
    """
    Lee data/apps/*.yaml y devuelve:
    - apps_by_vertical: {"executive_b2b": [...], "ai_systems": [...], "open_lab": [...]}
    - embargoed_apps: slugs en incubating o con launch_date > today
    - open_lab_apps: slugs de aplicaciones pertenecientes a open_lab
    """
    apps_by_vertical: Dict[str, List[Dict[str, Any]]] = {
        "executive_b2b": [],
        "ai_systems": [],
        "open_lab": [],
    }
    embargoed_apps: Set[str] = set()
    open_lab_apps: Set[str] = set()

    for fpath in sorted(apps_dir.glob("*.yaml")):
        with open(fpath, "r", encoding="utf-8") as f:
            app_meta = yaml.safe_load(f) or {}

        slug = str(app_meta.get("slug") or fpath.stem).strip()
        vertical = _resolve_app_vertical(app_meta)
        if vertical == "open_lab":
            open_lab_apps.add(slug)

        yaml_status = str(app_meta.get("status") or "").strip().lower()
        launch_d = _parse_date(app_meta.get("launch_date"))
        if yaml_status in FORBIDDEN_STATUSES or yaml_status not in PUBLISHED_APP_STATUSES or (launch_d and launch_d > today):
            embargoed_apps.add(slug)
            continue

        tech_items: List[str] = []
        for layer in app_meta.get("tech") or []:
            if isinstance(layer, dict):
                tech_items.extend(str(x) for x in (layer.get("items") or []))

        apps_by_vertical[vertical].append({
            "slug": slug,
            "order": int(app_meta.get("order") or 999),
            "vertical": vertical,
            "status": yaml_status,
            "version": str(app_meta.get("current_version") or "v1.0.0"),
            "launch_date": launch_d.isoformat() if launch_d else "",
            "title_en": _resolve_i18n(app_meta.get("title"), "en") or slug,
            "title_es": _resolve_i18n(app_meta.get("title"), "es") or slug,
            "tagline_en": _resolve_i18n(app_meta.get("tagline"), "en"),
            "summary_en": _resolve_i18n(app_meta.get("summary"), "en", ),
            "app_url": str(app_meta.get("app_url") or f"/apps/{slug}/"),
            "ficha_en": f"/en/apps/{slug}/",
            "ficha_es": f"/es/apps/{slug}/",
            "tech": tech_items[:10],
        })

    for v in apps_by_vertical:
        apps_by_vertical[v].sort(key=lambda x: (x["order"], x["slug"]))

    return apps_by_vertical, embargoed_apps, open_lab_apps


def load_published_kits(
    kits_path: Path,
    today: date,
    embargoed_apps: Set[str],
) -> Dict[str, List[Dict[str, Any]]]:
    """Lee data/pulse/kits.yaml y filtra estrictamente kits/suites publicados bajo INV-AUTO-6."""
    kits_by_vertical: Dict[str, List[Dict[str, Any]]] = {
        "executive_b2b": [],
        "ai_systems": [],
    }
    if not kits_path.is_file():
        return kits_by_vertical

    with open(kits_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    raw_items: List[Tuple[str, Dict[str, Any]]] = []
    if isinstance(data.get("mega_bundle"), dict):
        raw_items.append(("mega_bundle", data["mega_bundle"]))
    for s in data.get("suites") or []:
        if isinstance(s, dict):
            raw_items.append(("suite", s))
    for k in data.get("kits") or []:
        if isinstance(k, dict):
            raw_items.append(("kit", k))

    for kind, item in raw_items:
        item_id = str(item.get("id") or "").strip()
        item_slug = str(item.get("slug") or item_id).strip()
        raw_status = str(item.get("status") or "").strip().lower()
        pub_d = _parse_date(item.get("publish_date"))
        if _is_embargoed_or_unpublished(
            status=raw_status,
            pub_date=pub_d,
            today=today,
            allowed_statuses=PUBLISHED_KIT_STATUSES,
            visibility="public",
            embargoed_apps=embargoed_apps,
            asset_id=item_id,
            slug=item_slug,
        ):
            continue

        vertical = _resolve_kit_vertical(item)
        deliverables_en = [_clean_text(d, 80) for d in (item.get("deliverables_en") or [])]
        kits_by_vertical[vertical].append({
            "id": item_id,
            "slug": item_slug,
            "kind": kind,
            "version": str(item.get("version") or "v1.0.0"),
            "price": _clean_text(item.get("price") or "", 24),
            "original_price": _clean_text(item.get("original_price") or "", 24),
            "title_en": _clean_text(item.get("title_en") or item.get("title_es") or item_id, 120),
            "title_es": _clean_text(item.get("title_es") or item.get("title_en") or item_id, 120),
            "desc_en": _clean_text(item.get("description_en") or item.get("description_es") or "", 240),
            "url_en": f"/en/resources/#{item_id}",
            "url_es": f"/es/recursos/#{item_id}",
            "guide_url_en": str(item.get("guide_url_en") or item.get("article_url_en") or ""),
            "guide_url_es": str(item.get("guide_url_es") or item.get("article_url_es") or ""),
            "deliverables_en": deliverables_en,
            "publish_date": pub_d.isoformat() if pub_d else "",
        })

    return kits_by_vertical


def _classify_post_vertical(post: Dict[str, Any], open_lab_apps: Set[str]) -> Optional[str]:
    """Asigna un post publicado a `executive_b2b`, `ai_systems` o None si pertenece a Open Lab / editorial general."""
    pid = str(post.get("id") or "").strip()
    slug = str(post.get("slug") or "").strip()
    rel_app = str(post.get("related_app") or "").strip() or None
    cat = str(post.get("category") or "").strip()
    series = str(post.get("series") or "").strip()

    if rel_app and rel_app in open_lab_apps:
        return None
    if pid.startswith(("app-lifeops", "app-openweather", "app_openweather", "app_conversor", "app_flashcards", "game_snake", "founderz-", "app-reading")):
        return None

    if rel_app == "pulse" or pid.startswith(("pulse-", "helix-", "ia_agents_part")) or pid in _AI_SYSTEMS_POST_IDS:
        return "ai_systems"

    if (
        cat == "Estrategia y Operaciones"
        or pid.startswith(("obs_", "obs-", "sop-ingenieria", "sop_ingenieria"))
        or (rel_app == "obs-management" and (series == "Agentic Radar" or pid in _EXEC_B2B_POST_IDS))
        or pid in _EXEC_B2B_POST_IDS
    ):
        return "executive_b2b"

    return None


def load_published_posts(
    index_path: Path,
    today: date,
    embargoed_apps: Set[str],
    open_lab_apps: Set[str],
) -> Dict[str, List[Dict[str, Any]]]:
    """Lee data/pulse/private/index.json y filtra estrictamente posts publicados de executive_b2b y ai_systems."""
    posts_by_vertical: Dict[str, List[Dict[str, Any]]] = {
        "executive_b2b": [],
        "ai_systems": [],
    }
    if not index_path.is_file():
        return posts_by_vertical

    with open(index_path, "r", encoding="utf-8") as f:
        assets = json.load(f)

    for item in assets:
        if not isinstance(item, dict) or item.get("asset_type") != "post":
            continue

        pid = str(item.get("id") or "").strip()
        slug = str(item.get("slug") or pid).strip()
        status = str(item.get("status") or "").strip().lower()
        vis = str(item.get("visibility") or "private").strip().lower()
        pub_d = _parse_date(item.get("publish_date"))
        rel_app = item.get("related_app")

        if _is_embargoed_or_unpublished(
            status=status,
            pub_date=pub_d,
            today=today,
            allowed_statuses=PUBLISHED_POST_STATUSES,
            visibility=vis,
            related_app=rel_app,
            embargoed_apps=embargoed_apps,
            asset_id=pid,
            slug=slug,
        ):
            continue

        vertical = _classify_post_vertical(item, open_lab_apps)
        if vertical not in posts_by_vertical:
            continue

        url_en = str(item.get("url_en") or "").strip()
        url_es = str(item.get("url_es") or "").strip()
        if not url_en and not url_es:
            continue

        posts_by_vertical[vertical].append({
            "id": pid,
            "slug": slug,
            "vertical": vertical,
            "title_en": _clean_text(item.get("title_en") or item.get("title_es") or pid, 130),
            "title_es": _clean_text(item.get("title_es") or item.get("title_en") or pid, 130),
            "brief_en": _clean_text(item.get("brief_en") or item.get("brief_es") or "", 220),
            "url_en": url_en or url_es,
            "url_es": url_es or url_en,
            "publish_date": pub_d.isoformat() if pub_d else "",
            "reading_time_min": int(item.get("reading_time_min") or 0),
            "tags": [_clean_text(t, 40) for t in (item.get("tags") or [])[:6]],
            "related_app": rel_app,
        })

    for v in posts_by_vertical:
        posts_by_vertical[v].sort(key=lambda x: (x["publish_date"], x["id"]), reverse=True)

    return posts_by_vertical


def _select_curated_posts(
    posts: List[Dict[str, Any]],
    priority_ids: Tuple[str, ...],
    max_items: int,
) -> List[Dict[str, Any]]:
    by_id = {p["id"]: p for p in posts}
    selected: List[Dict[str, Any]] = []
    seen: Set[str] = set()
    for pid in priority_ids:
        if pid in by_id and pid not in seen:
            selected.append(by_id[pid])
            seen.add(pid)
    for p in posts:
        if len(selected) >= max_items:
            break
        if p["id"] not in seen:
            selected.append(p)
            seen.add(p["id"])
    return selected[:max_items]


def render_llms_txt(
    *,
    apps_by_vertical: Dict[str, List[Dict[str, Any]]],
    kits_by_vertical: Dict[str, List[Dict[str, Any]]],
    posts_by_vertical: Dict[str, List[Dict[str, Any]]],
    today: date,
    base_url: str = BASE_URL,
) -> str:
    """Genera el contenido curado de `static/llms.txt` garantizando < 12 KB."""

    def build_doc(max_exec_posts: int, max_ai_posts: int) -> str:
        lines: List[str] = [
            "# Datalaria",
            "",
            (
                "> Quantitative decision engineering, supply chain risk engines, and "
                "production-ready AI systems (EN-first with ES parity, zero hype). "
                f"Catalog snapshot: {today.isoformat()}."
            ),
            "",
            f"- Portal (EN): {base_url}/en/",
            f"- Portal (ES): {base_url}/es/",
            f"- Apps & Live Sandboxes: {base_url}/en/apps/",
            f"- Executive Kits & Decision Packs: {base_url}/en/resources/",
            f"- Extended Technical Index: {base_url}/llms-full.txt",
            "",
            "## Executive B2B (Operations, Supply Chain & Decision Engineering)",
            "",
        ]

        for app in apps_by_vertical["executive_b2b"]:
            lines.append(
                f"- [{app['title_en']} ({app['version']})]({base_url}{app['ficha_en']}): "
                f"{_clean_text(app['tagline_en'], 160)} | Live Sandbox: {base_url}{app['app_url']}"
            )

        for kit in kits_by_vertical["executive_b2b"]:
            price_tag = f" ({kit['price']})" if kit["price"] else ""
            lines.append(
                f"- [{kit['title_en']}{price_tag}]({base_url}{kit['url_en']}): "
                f"{_clean_text(kit['desc_en'], 165)}"
            )

        exec_posts = _select_curated_posts(
            posts_by_vertical["executive_b2b"], _CURATED_EXEC_B2B_PRIORITY, max_exec_posts
        )
        for p in exec_posts:
            lines.append(
                f"- [{p['title_en']}]({base_url}{p['url_en']}): {_clean_text(p['brief_en'], 155)}"
            )

        lines.extend([
            "",
            "## AI Systems (Spec-Driven Development, RAG & Content Ops)",
            "",
        ])

        for app in apps_by_vertical["ai_systems"]:
            lines.append(
                f"- [{app['title_en']} ({app['version']})]({base_url}{app['ficha_en']}): "
                f"{_clean_text(app['tagline_en'], 160)} | Live Sandbox: {base_url}{app['app_url']}"
            )

        for kit in kits_by_vertical["ai_systems"]:
            price_tag = f" ({kit['price']})" if kit["price"] else ""
            lines.append(
                f"- [{kit['title_en']}{price_tag}]({base_url}{kit['url_en']}): "
                f"{_clean_text(kit['desc_en'], 165)}"
            )

        ai_posts = _select_curated_posts(
            posts_by_vertical["ai_systems"], _CURATED_AI_SYSTEMS_PRIORITY, max_ai_posts
        )
        for p in ai_posts:
            lines.append(
                f"- [{p['title_en']}]({base_url}{p['url_en']}): {_clean_text(p['brief_en'], 155)}"
            )

        open_lab_names = ", ".join(a["title_en"] for a in apps_by_vertical["open_lab"])
        lines.extend([
            "",
            "## Open Lab (Secondary)",
            "",
            (
                f"- [Datalaria Open Lab Sandboxes]({base_url}/en/apps/#vertical-open-lab): "
                f"Public engineering & educational sandboxes ({open_lab_names})."
            ),
            "",
            "## Machine-Readable Endpoints",
            "",
            f"- [Extended Technical Index (llms-full.txt)]({base_url}/llms-full.txt)",
            f"- [XML Sitemap]({base_url}/sitemap.xml)",
            "",
        ])
        return "\n".join(lines)

    # Ajuste determinista para asegurar < 12 KB
    for exec_n, ai_n in ((10, 10), (8, 8), (6, 6), (4, 4), (2, 2), (0, 0)):
        candidate = build_doc(exec_n, ai_n)
        if len(candidate.encode("utf-8")) < MAX_LLMS_TXT_BYTES:
            return candidate

    return build_doc(0, 0)[: MAX_LLMS_TXT_BYTES - 1]


def render_llms_full_txt(
    *,
    apps_by_vertical: Dict[str, List[Dict[str, Any]]],
    kits_by_vertical: Dict[str, List[Dict[str, Any]]],
    posts_by_vertical: Dict[str, List[Dict[str, Any]]],
    today: date,
    base_url: str = BASE_URL,
) -> str:
    """Genera el índice técnico ampliado `static/llms-full.txt` para `executive_b2b` y `ai_systems`."""
    lines: List[str] = [
        "# Datalaria — Extended Technical Index (llms-full.txt)",
        "",
        (
            "> Deterministic technical catalog of published Executive B2B and AI Systems assets "
            f"(apps, decision kits, and bilingual EN/ES engineering articles). Generated: {today.isoformat()}."
        ),
        "",
        f"- Canonical Portal EN: {base_url}/en/",
        f"- Canonical Portal ES: {base_url}/es/",
        f"- Compact Summary (llms.txt): {base_url}/llms.txt",
        f"- Sitemap: {base_url}/sitemap.xml",
        "",
        "---",
        "",
        "## 1. Executive B2B — Production Apps",
        "",
    ]

    for app in apps_by_vertical["executive_b2b"]:
        tech_str = ", ".join(app["tech"]) if app["tech"] else "Web / Python"
        lines.extend([
            f"### {app['title_en']} ({app['version']})",
            f"- **Title (ES):** {app['title_es']}",
            f"- **Live Sandbox URL:** {base_url}{app['app_url']}",
            f"- **Technical Spec Page (EN / ES):** {base_url}{app['ficha_en']} | {base_url}{app['ficha_es']}",
            f"- **Release Date:** {app['launch_date']}",
            f"- **Stack:** {tech_str}",
            f"- **Summary:** {app['summary_en'] or app['tagline_en']}",
            "",
        ])

    lines.extend(["## 2. Executive B2B — Decision Kits & Suites", ""])
    for kit in kits_by_vertical["executive_b2b"]:
        deliv = ", ".join(kit["deliverables_en"]) if kit["deliverables_en"] else "Excel .xlsx + PPTX + PDF Guide"
        guide_part = f" | Guide (EN): {base_url}{kit['guide_url_en']}" if kit["guide_url_en"] else ""
        lines.extend([
            f"- **[{kit['title_en']}]({base_url}{kit['url_en']})** (`{kit['id']}`, `{kit['version']}`, `{kit['price']}`): "
            f"{kit['desc_en']} Deliverables: {deliv}. ES: {base_url}{kit['url_es']}{guide_part}",
        ])

    lines.extend(["", "## 3. Executive B2B — Engineering & Operations Articles", ""])
    for p in posts_by_vertical["executive_b2b"]:
        rt = f" ({p['reading_time_min']} min)" if p["reading_time_min"] else ""
        tags = f" | Tags: {', '.join(p['tags'])}" if p["tags"] else ""
        lines.append(
            f"- **[{p['title_en']}]({base_url}{p['url_en']})** [{p['publish_date']}{rt}]: "
            f"{p['brief_en']} (ES: {base_url}{p['url_es']}{tags})"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 4. AI Systems — Production Apps",
        "",
    ])

    for app in apps_by_vertical["ai_systems"]:
        tech_str = ", ".join(app["tech"]) if app["tech"] else "React / TypeScript / Python"
        lines.extend([
            f"### {app['title_en']} ({app['version']})",
            f"- **Title (ES):** {app['title_es']}",
            f"- **Live Sandbox URL:** {base_url}{app['app_url']}",
            f"- **Technical Spec Page (EN / ES):** {base_url}{app['ficha_en']} | {base_url}{app['ficha_es']}",
            f"- **Release Date:** {app['launch_date']}",
            f"- **Stack:** {tech_str}",
            f"- **Summary:** {app['summary_en'] or app['tagline_en']}",
            "",
        ])

    lines.extend(["## 5. AI Systems — Kits & Toolkits", ""])
    for kit in kits_by_vertical["ai_systems"]:
        deliv = ", ".join(kit["deliverables_en"]) if kit["deliverables_en"] else "Excel + Connectors + CLI + PDF Guide"
        guide_part = f" | Guide (EN): {base_url}{kit['guide_url_en']}" if kit["guide_url_en"] else ""
        lines.append(
            f"- **[{kit['title_en']}]({base_url}{kit['url_en']})** (`{kit['id']}`, `{kit['version']}`, `{kit['price']}`): "
            f"{kit['desc_en']} Deliverables: {deliv}. ES: {base_url}{kit['url_es']}{guide_part}"
        )

    lines.extend(["", "## 6. AI Systems — Technical Articles", ""])
    for p in posts_by_vertical["ai_systems"]:
        rt = f" ({p['reading_time_min']} min)" if p["reading_time_min"] else ""
        tags = f" | Tags: {', '.join(p['tags'])}" if p["tags"] else ""
        lines.append(
            f"- **[{p['title_en']}]({base_url}{p['url_en']})** [{p['publish_date']}{rt}]: "
            f"{p['brief_en']} (ES: {base_url}{p['url_es']}{tags})"
        )

    open_lab_entries = [
        f"{a['title_en']} ({base_url}{a['app_url']})" for a in apps_by_vertical["open_lab"]
    ]
    lines.extend([
        "",
        "---",
        "",
        "## 7. Open Lab (Secondary Mention)",
        "",
        (
            f"- Secondary public engineering & EdTech showcase ({base_url}/en/apps/#vertical-open-lab | "
            f"{base_url}/es/apps/#vertical-open-lab): {', '.join(open_lab_entries)}."
        ),
        "",
    ])
    return "\n".join(lines)


def generate_llms_files(
    *,
    index_path: Path = INDEX_PRIVATE_PATH,
    apps_dir: Path = APPS_DIR,
    kits_path: Path = KITS_PATH,
    out_llms_path: Path = OUTPUT_LLMS_PATH,
    out_llms_full_path: Path = OUTPUT_LLMS_FULL_PATH,
    today: Optional[date] = None,
    base_url: str = BASE_URL,
) -> Dict[str, Any]:
    """Orquesta la generación determinista de `static/llms.txt` y `static/llms-full.txt`."""
    ref_date = today or date.today()
    apps_by_vertical, embargoed_apps, open_lab_apps = load_published_apps(apps_dir, ref_date)
    kits_by_vertical = load_published_kits(kits_path, ref_date, embargoed_apps)
    posts_by_vertical = load_published_posts(index_path, ref_date, embargoed_apps, open_lab_apps)

    llms_content = render_llms_txt(
        apps_by_vertical=apps_by_vertical,
        kits_by_vertical=kits_by_vertical,
        posts_by_vertical=posts_by_vertical,
        today=ref_date,
        base_url=base_url,
    )
    llms_full_content = render_llms_full_txt(
        apps_by_vertical=apps_by_vertical,
        kits_by_vertical=kits_by_vertical,
        posts_by_vertical=posts_by_vertical,
        today=ref_date,
        base_url=base_url,
    )

    llms_bytes = len(llms_content.encode("utf-8"))
    if llms_bytes >= MAX_LLMS_TXT_BYTES:
        raise ValueError(f"static/llms.txt excede el límite de 12 KB ({llms_bytes} bytes)")

    out_llms_path.parent.mkdir(parents=True, exist_ok=True)
    out_llms_path.write_text(llms_content, encoding="utf-8")
    out_llms_full_path.parent.mkdir(parents=True, exist_ok=True)
    out_llms_full_path.write_text(llms_full_content, encoding="utf-8")

    return {
        "date": ref_date.isoformat(),
        "llms_txt_bytes": llms_bytes,
        "llms_full_bytes": len(llms_full_content.encode("utf-8")),
        "embargoed_apps": sorted(embargoed_apps),
        "counts": {
            "exec_apps": len(apps_by_vertical["executive_b2b"]),
            "exec_kits": len(kits_by_vertical["executive_b2b"]),
            "exec_posts": len(posts_by_vertical["executive_b2b"]),
            "ai_apps": len(apps_by_vertical["ai_systems"]),
            "ai_kits": len(kits_by_vertical["ai_systems"]),
            "ai_posts": len(posts_by_vertical["ai_systems"]),
            "open_lab_apps": len(apps_by_vertical["open_lab"]),
        },
    }


def main(argv: Optional[List[str]] = None) -> int:
    _configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="Genera static/llms.txt y static/llms-full.txt bajo INV-AUTO-6.")
    parser.add_argument("--today", help="Fecha de referencia ISO (YYYY-MM-DD) para auditoría/tests.", default=None)
    args = parser.parse_args(argv)

    ref_date = _parse_date(args.today) if args.today else date.today()
    if args.today and ref_date is None:
        print(f"[ERROR] Fecha --today inválida: {args.today}", file=sys.stderr)
        return 2

    summary = generate_llms_files(today=ref_date)
    print(
        f"[OK] GEO llms.txt generado ({summary['llms_txt_bytes']} B < 12 KB) | "
        f"llms-full.txt ({summary['llms_full_bytes']} B) | "
        f"Embargados excluidos: {summary['embargoed_apps']} | "
        f"Activos: {summary['counts']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
