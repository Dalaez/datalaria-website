"""Generador de snapshot de datos reales para Home 2027 (Mockups D y E).

Lee unicamente archivos del repositorio sin realizar peticiones de red:
  - data/apps/*.yaml
  - data/pulse/kits.yaml
  - content/{es,en}/posts/*/index.md (draft != true y date <= SNAPSHOT_DATE)

Incrusta el JSON compacto en los mockups indicados (D y E)
entre los marcadores <!--SNAPSHOT:START--> y <!--SNAPSHOT:END-->.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parents[4]
MOCKUPS_DIR = REPO_ROOT / "specs" / "portal" / "home-2027" / "mockups"
TARGET_HTMLS = [
    MOCKUPS_DIR / "d-executive-bento-v2.html",
    MOCKUPS_DIR / "e-executive-minimal.html",
]
SNAPSHOT_DATE = "2026-11-26"

START_MARK = "<!--SNAPSHOT:START-->"
END_MARK = "<!--SNAPSHOT:END-->"

PILLARS = {
    "es": [
        ("tech", "IA, Ingeniería y Proyectos"),
        ("strategy", "Estrategia y Operaciones"),
        ("startups", "Startups"),
        ("pioneers", "Pioneros y Referentes"),
        ("culture", "Cultura Tech y Media"),
    ],
    "en": [
        ("tech", "AI, Engineering & Projects"),
        ("strategy", "Strategy & Operations"),
        ("startups", "Startups"),
        ("pioneers", "Pioneers & Icons"),
        ("culture", "Tech Culture & Media"),
    ],
}


def resolve_vertical(slug: str, data: dict) -> str:
    """Aplica brand_vertical con fallback determinista segun specs/portal/spec.md §3.1."""
    bv = (data.get("brand_vertical") or "").strip()
    if bv in ("executive_b2b", "ai_systems", "open_lab"):
        return bv
    tier = (data.get("tier") or "").strip()
    if slug == "obs-management" or (tier == "b2b" and slug not in ("pulse", "helix")):
        return "executive_b2b"
    if slug in ("pulse", "helix"):
        return "ai_systems"
    return "open_lab"


def find_app_cover(slug: str, lang: str) -> str:
    candidate = REPO_ROOT / "content" / lang / "apps" / slug / "cover.png"
    if candidate.exists():
        return f"../../../../content/{lang}/apps/{slug}/cover.png"
    fallback = REPO_ROOT / "content" / "es" / "apps" / slug / "cover.png"
    if fallback.exists():
        return f"../../../../content/es/apps/{slug}/cover.png"
    return ""


def load_apps() -> list[dict]:
    apps = []
    for path in sorted((REPO_ROOT / "data" / "apps").glob("*.yaml")):
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        slug = raw.get("slug") or path.stem
        releases = raw.get("releases") or []
        first_rel = next((r for r in releases if r.get("state") == "released"), None)
        rel_obj = None
        if first_rel:
            changes_es = [c.get("es", "") for c in (first_rel.get("changes") or []) if isinstance(c, dict) and c.get("es")]
            changes_en = [c.get("en", "") for c in (first_rel.get("changes") or []) if isinstance(c, dict) and c.get("en")]
            rel_obj = {
                "version": str(first_rel.get("version") or raw.get("current_version") or ""),
                "date": str(first_rel.get("date") or "")[:10],
                "title_es": (first_rel.get("title") or {}).get("es", ""),
                "title_en": (first_rel.get("title") or {}).get("en", ""),
                "changes_es": changes_es[:4],
                "changes_en": changes_en[:4],
            }
        title = raw.get("title") or {}
        tagline = raw.get("tagline") or {}
        summary = raw.get("summary") or {}
        apps.append({
            "slug": slug,
            "order": int(raw.get("order") or 99),
            "vertical": resolve_vertical(slug, raw),
            "status": str(raw.get("status") or "incubating"),
            "launch_date": str(raw.get("launch_date") or "")[:10],
            "version": str(raw.get("current_version") or ""),
            "icon": str(raw.get("icon") or ""),
            "app_url": str(raw.get("app_url") or f"/apps/{slug}/"),
            "demo_url": str(raw.get("demo_url") or raw.get("app_url") or f"/apps/{slug}/"),
            "title_es": str(title.get("es") or slug),
            "title_en": str(title.get("en") or title.get("es") or slug),
            "tagline_es": str(tagline.get("es") or summary.get("es") or ""),
            "tagline_en": str(tagline.get("en") or summary.get("en") or tagline.get("es") or ""),
            "cover_es": find_app_cover(slug, "es"),
            "cover_en": find_app_cover(slug, "en"),
            "release": rel_obj,
        })
    v_rank = {"executive_b2b": 0, "ai_systems": 1, "open_lab": 2}
    apps.sort(key=lambda a: (v_rank.get(a["vertical"], 9), a["order"], a["slug"]))
    return apps


def normalize_checkout(url: str) -> str:
    url = (url or "").strip()
    if not url or url == "#":
        return "#"
    if "embed=1" in url:
        return url
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}embed=1"


def resolve_static_preview(img_path: str) -> str:
    img_path = (img_path or "").strip()
    if not img_path:
        return ""
    rel = img_path.lstrip("/")
    if (REPO_ROOT / "static" / rel).exists():
        return f"../../../../static/{rel}"
    return ""


def infer_kit_preview(kit_id: str, lang: str) -> str:
    """Resuelve preview real 1600x980 desde static/images/recursos/ si falta en YAML."""
    aliases = {
        "mega-bundle": ["MegaBundle.png"],
        "suite-01": [f"suite-01-preview-{lang}.png", "Strategy.png"],
        "suite-02": [f"suite-02-preview-{lang}.png", "Decision.png"],
        "suite-03": [f"suite-03-preview-{lang}.png", "Control.png"],
        "pack-sdd": [f"helix-preview-{lang}.png"],
        "suite-sdd": [f"helix-preview-{lang}.png"],
    }
    short = kit_id.removeprefix("pack-")
    candidates = aliases.get(kit_id, []) + [
        f"{short}-preview-{lang}.png",
        f"{short}-preview-es.png",
        f"{short}.png",
    ]
    for name in candidates:
        res = resolve_static_preview(f"/images/recursos/{name}")
        if res:
            return res
    return ""


def load_kits() -> list[dict]:
    raw = yaml.safe_load((REPO_ROOT / "data" / "pulse" / "kits.yaml").read_text(encoding="utf-8")) or {}
    items = []
    if raw.get("mega_bundle"):
        items.append(raw["mega_bundle"])
    items.extend(raw.get("suites") or [])
    items.extend(raw.get("kits") or [])

    out = []
    for it in items:
        kid = str(it.get("id") or "")
        guide_es = it.get("guide_url_es") or it.get("article_url_es") or ""
        guide_en = it.get("guide_url_en") or it.get("article_url_en") or ""
        prev_es = resolve_static_preview(it.get("preview_image_es") or "") or infer_kit_preview(kid, "es")
        prev_en = resolve_static_preview(it.get("preview_image_en") or "") or infer_kit_preview(kid, "en")
        out.append({
            "id": kid,
            "slug": str(it.get("slug") or ""),
            "type": str(it.get("type") or "kit"),
            "status": str(it.get("status") or "coming"),
            "publish_date": str(it.get("publish_date") or "")[:10],
            "price": str(it.get("price") or ""),
            "original_price": str(it.get("original_price") or ""),
            "checkout_url": normalize_checkout(it.get("checkout_url") or "#"),
            "title_es": str(it.get("title_es") or ""),
            "title_en": str(it.get("title_en") or it.get("title_es") or ""),
            "desc_es": str(it.get("description_es") or ""),
            "desc_en": str(it.get("description_en") or it.get("description_es") or ""),
            "deliverables_es": list(it.get("deliverables_es") or []),
            "deliverables_en": list(it.get("deliverables_en") or []),
            "preview_es": prev_es,
            "preview_en": prev_en,
            "guide_es": str(guide_es),
            "guide_en": str(guide_en),
        })
    return out


def parse_frontmatter(text: str) -> tuple[dict, str]:
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n?(.*)$", text, flags=re.DOTALL)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        fm = {}
    return fm, m.group(2)


def find_post_cover(post_dir: Path, lang: str, fm: dict) -> str:
    cover_fm = (fm.get("cover") or {}) if isinstance(fm.get("cover"), dict) else {}
    img_name = (cover_fm.get("image") or "").strip()
    candidates = ([img_name] if img_name else []) + ["cover.png", "cover.jpg", "cover.PNG", "cover.webp", "cover.jpeg"]
    for name in candidates:
        if (post_dir / name).is_file():
            return f"../../../../content/{lang}/posts/{post_dir.name}/{name}"
    return ""


def load_posts_lang(lang: str) -> dict:
    posts_root = REPO_ROOT / "content" / lang / "posts"
    cat_to_key = {name: key for key, name in PILLARS[lang]}
    buckets: dict[str, list[dict]] = {key: [] for key, _ in PILLARS[lang]}
    all_posts: list[dict] = []

    for md_path in sorted(posts_root.glob("*/index.md")):
        fm, body = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        if fm.get("draft") is True:
            continue
        date_str = str(fm.get("date") or "")[:10]
        if not date_str or date_str > SNAPSHOT_DATE:
            continue
        cat_raw = str(fm.get("category") or "").strip()
        pkey = cat_to_key.get(cat_raw, "tech")
        words = len(re.findall(r"\S+", re.sub(r"\{\{[<%].*?[%>]\}\}", " ", body)))
        minutes = max(1, round(words / 220))
        cover = find_post_cover(md_path.parent, lang, fm)
        tags = [str(t) for t in (fm.get("tags") or []) if t][:5]
        entry = {
            "t": str(fm.get("title") or md_path.parent.name),
            "d": date_str,
            "m": minutes,
            "c": pkey,
            "u": f"https://datalaria.com/{lang}/posts/{md_path.parent.name}/",
            "img": cover,
            "tags": tags,
        }
        all_posts.append(entry)
        buckets[pkey].append(entry)

    all_posts.sort(key=lambda p: (p["d"], p["t"]), reverse=True)
    pillars_out = []
    for key, name in PILLARS[lang]:
        items = sorted(buckets[key], key=lambda p: (p["d"], p["t"]), reverse=True)
        pillars_out.append({
            "key": key,
            "name": name,
            "count": len(items),
            "recent": items[:6],
        })

    return {
        "total": len(all_posts),
        "pillars": pillars_out,
        "search": all_posts,
    }


def build_snapshot() -> dict:
    return {
        "generated_at": SNAPSHOT_DATE,
        "apps": load_apps(),
        "kits": load_kits(),
        "posts": {
            "en": load_posts_lang("en"),
            "es": load_posts_lang("es"),
        },
    }


def inject_into_html(snapshot: dict, target_html: Path) -> int:
    if not target_html.exists():
        print(f"AVISO: plantilla no encontrada, se omite: {target_html}")
        return 0
    html = target_html.read_text(encoding="utf-8")
    if START_MARK not in html or END_MARK not in html:
        print(f"AVISO: faltan marcadores {START_MARK} / {END_MARK} en {target_html}, se omite.")
        return 0
    payload = json.dumps(snapshot, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    updated = re.sub(
        re.escape(START_MARK) + r".*?" + re.escape(END_MARK),
        f"{START_MARK}{payload}{END_MARK}",
        html,
        count=1,
        flags=re.DOTALL,
    )
    target_html.write_text(updated, encoding="utf-8")
    return len(payload)


def main() -> int:
    snap = build_snapshot()
    injected = []
    for target in TARGET_HTMLS:
        size = inject_into_html(snap, target)
        if size > 0:
            injected.append(f"{target.name} ({size} chars)")
    print(
        f"Snapshot incrustado en [{', '.join(injected)}] -> "
        f"{len(snap['apps'])} apps, {len(snap['kits'])} kits, "
        f"{snap['posts']['es']['total']} posts ES / {snap['posts']['en']['total']} posts EN."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
