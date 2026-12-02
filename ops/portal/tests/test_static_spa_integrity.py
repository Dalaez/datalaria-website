"""Suite anti-regresión de integridad de bundles SPA en static/apps/ (Constitución Art. 2 y 3).

Previene despliegues parciales en Netlify (incidente c6e4cd94 en LifeOps), donde un
`git commit -a` actualiza `index.html` y elimina hashes antiguos dejando los nuevos
bundles `.js`/`.css` compilados por Vite como untracked (`??`), provocando 404 y
pantalla en blanco en producción.
"""

from __future__ import annotations

import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
STATIC_APPS_DIR = REPO_ROOT / "static" / "apps"

FORBIDDEN_EXTENSIONS = {".py", ".sql", ".env", ".ipynb", ".pyc"}
ASSET_REF_RE = re.compile(r"""(?:\./|assets/)([A-Za-z0-9._-]+\.(?:js|css))""")


class _LocalAssetHTMLParser(HTMLParser):
    """Extrae referencias locales a scripts, hojas de estilo e iconos en index.html."""

    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "script":
            src = attr_map.get("src")
            if src:
                self.refs.append(src)
        elif tag == "link":
            rel = (attr_map.get("rel") or "").lower()
            href = attr_map.get("href")
            if href and any(k in rel for k in ("stylesheet", "modulepreload", "icon", "manifest")):
                self.refs.append(href)


def _git_ls_files(*patterns: str) -> set[str]:
    proc = subprocess.run(
        ["git", "ls-files", *patterns],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    return {line.strip().replace("\\", "/") for line in proc.stdout.splitlines() if line.strip()}


def _git_untracked_files(*paths: str) -> set[str]:
    proc = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", *paths],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    return {line.strip().replace("\\", "/") for line in proc.stdout.splitlines() if line.strip()}


def _tracked_spa_index_files() -> list[Path]:
    tracked = _git_ls_files("static/apps/*/index.html", "static/apps/*/*/index.html")
    return sorted(REPO_ROOT / rel for rel in tracked)


def _is_relative_local_asset(ref: str) -> bool:
    cleaned = ref.split("?", 1)[0].split("#", 1)[0].strip()
    if not cleaned:
        return False
    lowered = cleaned.lower()
    if lowered.startswith(("http://", "https://", "//", "data:", "mailto:", "javascript:", "/")):
        return False
    return True


def _resolve_html_local_assets(index_path: Path) -> list[Path]:
    parser = _LocalAssetHTMLParser()
    parser.feed(index_path.read_text(encoding="utf-8"))
    resolved: list[Path] = []
    for raw_ref in parser.refs:
        if not _is_relative_local_asset(raw_ref):
            continue
        cleaned = raw_ref.split("?", 1)[0].split("#", 1)[0].strip()
        resolved.append((index_path.parent / cleaned).resolve())
    return resolved


def _extract_vite_chunk_paths(index_path: Path) -> list[Path]:
    assets_dir = index_path.parent / "assets"
    if not assets_dir.is_dir():
        return []
    found: set[Path] = set()
    for asset_path in _resolve_html_local_assets(index_path):
        if asset_path.suffix == ".js" and asset_path.is_file():
            content = asset_path.read_text(encoding="utf-8", errors="ignore")
            for match in ASSET_REF_RE.finditer(content):
                candidate = (assets_dir / match.group(1)).resolve()
                if candidate.is_file():
                    found.add(candidate)
    return sorted(found)


def test_static_spa_html_assets_exist_on_disk() -> None:
    """Todo script/CSS/icono relativo referenciado en static/apps/**/index.html debe existir en disco."""
    index_files = _tracked_spa_index_files()
    assert index_files, "No se encontraron index.html trackeados bajo static/apps/."

    missing: list[str] = []
    for index_path in index_files:
        for asset_path in _resolve_html_local_assets(index_path):
            if not asset_path.is_file():
                rel_html = index_path.relative_to(REPO_ROOT).as_posix()
                rel_asset = asset_path.relative_to(REPO_ROOT).as_posix() if asset_path.is_relative_to(REPO_ROOT) else str(asset_path)
                missing.append(f"{rel_html} -> {rel_asset}")

    assert not missing, f"Assets referenciados en HTML ausentes en disco: {missing}"


def test_static_spa_assets_and_vite_chunks_are_tracked_in_git() -> None:
    """Anti-regresión c6e4cd94: ningún asset de SPA compilada en static/apps/ puede quedar untracked."""
    tracked_all = _git_ls_files("static/apps/")
    untracked_assets = _git_untracked_files("static/apps/")

    untracked_referenced: list[str] = []
    untracked_compiled_bundles: list[str] = []

    for index_path in _tracked_spa_index_files():
        app_root_rel = index_path.parent.relative_to(REPO_ROOT).as_posix()
        required_paths = set(_resolve_html_local_assets(index_path)) | set(_extract_vite_chunk_paths(index_path))
        for asset_path in sorted(required_paths):
            if not asset_path.is_relative_to(REPO_ROOT):
                continue
            rel = asset_path.relative_to(REPO_ROOT).as_posix()
            if rel not in tracked_all:
                untracked_referenced.append(rel)

        # Cualquier .js/.css en assets/ de una app trackeada debe estar en Git
        assets_prefix = f"{app_root_rel}/assets/"
        for rel in sorted(untracked_assets):
            if rel.startswith(assets_prefix) and rel.endswith((".js", ".css")):
                untracked_compiled_bundles.append(rel)

    assert not untracked_referenced, (
        "Assets referenciados por index.html/Vite NO están trackeados en Git "
        f"(provocarán HTTP 404 en Netlify): {untracked_referenced}"
    )
    assert not untracked_compiled_bundles, (
        "Bundles compilados sin trackear en static/apps/*/assets/ "
        f"(ejecuta `git add static/apps/<slug>/assets/`): {untracked_compiled_bundles}"
    )


def test_static_apps_firewall_no_backend_or_secret_files() -> None:
    """Constitución Art. 2: cero archivos .py, .sql, .env, .ipynb o .pyc en static/apps/ trackeado."""
    tracked_all = _git_ls_files("static/apps/")
    violations = [
        rel
        for rel in sorted(tracked_all)
        if Path(rel).suffix.lower() in FORBIDDEN_EXTENSIONS or Path(rel).name == ".env"
    ]
    assert not violations, f"Violación del Firewall /static/ (Art. 2): {violations}"
