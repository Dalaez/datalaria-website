"""Suite determinista de contratos para Piloto #2 Mini-Simulador Ley de Little y Kingman (ADR-038 · SPEC-PORTAL-SIM-EMBED v1.1.0)."""

from __future__ import annotations

import gzip
import json
import re
import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
SHORTCODE_PATH = REPO_ROOT / "layouts" / "shortcodes" / "sim-little-kingman.html"
CSS_PATH = REPO_ROOT / "assets" / "css" / "extended" / "sim-widgets.css"
SPEC_PATH = REPO_ROOT / "specs" / "portal" / "embedded-simulators" / "spec.md"
POST_ES_PATH = REPO_ROOT / "content" / "es" / "posts" / "ley-little-formula-kingman-operaciones" / "index.md"
POST_EN_PATH = REPO_ROOT / "content" / "en" / "posts" / "littles-law-kingman-formula-operations" / "index.md"


def _extract_js_block(html: str) -> str:
    match = re.search(r"<script>(.*?)</script>", html, flags=re.DOTALL)
    assert match is not None, "No se encontró bloque <script> en sim-little-kingman.html"
    return match.group(1)


def _run_js_engine(params: dict) -> dict:
    js_src = _extract_js_block(SHORTCODE_PATH.read_text(encoding="utf-8"))
    harness = (
        "globalThis.window = globalThis;\n"
        "globalThis.document = { readyState: 'complete', querySelectorAll: () => [], getElementById: () => null };\n"
        "globalThis.sessionStorage = { getItem: () => '' };\n"
        + js_src
        + "\nconst res = window.__dlSimLittleKingmanEngine.runLittleKingman("
        + json.dumps(params)
        + ");\n"
        "console.log(JSON.stringify(res));\n"
    )
    proc = subprocess.run(
        ["node", "-e", harness],
        capture_output=True,
        text=True,
        check=True,
        cwd=str(REPO_ROOT),
    )
    return json.loads(proc.stdout.strip())


def test_inv_sim_11_zero_cdn_and_gzip_weight_budget() -> None:
    """INV-SIM-11: Zero-CDN estricto y payload combinado (sim-little-kingman + CSS) <= 15 KB gzip."""
    html = SHORTCODE_PATH.read_text(encoding="utf-8")
    css = CSS_PATH.read_text(encoding="utf-8")

    assert not re.search(r"<script[^>]+src\s*=", html, flags=re.IGNORECASE), "Prohibido cargar scripts externos/CDN."
    assert not re.search(r"<link[^>]+href\s*=\s*['\"]https?://", html, flags=re.IGNORECASE), "Prohibido cargar CSS CDN."

    combined_gz = gzip.compress((html + "\n" + css).encode("utf-8"), compresslevel=9)
    assert len(combined_gz) <= 15_360, f"Payload gzip excede 15 KB: {len(combined_gz)} bytes."


def test_inv_sim_9_deterministic_parity_with_d5_article() -> None:
    """INV-SIM-9: Paridad matemática exacta Kingman VUT + Ley de Little en Caso Base 85% / ts=4h / CV²=1."""
    base = _run_js_engine({"rhoPct": 85, "tsHours": 4.0, "ca2": 1.0, "cs2": 1.0})

    assert abs(base["u"] - (0.85 / 0.15)) <= 0.02, f"Factor U fuera de tolerancia: {base['u']}"
    assert abs(base["wq"] - 22.6667) <= 0.05, f"Espera Wq fuera de tolerancia: {base['wq']}"
    assert abs(base["w"] - 26.6667) <= 0.05, f"Lead Time W fuera de tolerancia: {base['w']}"
    assert abs(base["wip"] - 5.6667) <= 0.05, f"WIP Little L fuera de tolerancia: {base['wip']}"

    # Paridad también al 95% (Wq teórico = 76.00 h en tabla D5)
    p95 = _run_js_engine({"rhoPct": 95, "tsHours": 4.0, "ca2": 1.0, "cs2": 1.0})
    assert abs(p95["u"] - 19.0) <= 0.02
    assert abs(p95["wq"] - 76.0) <= 0.05


def test_inv_sim_10_lean_levers_cut_lead_time_by_over_75_pct() -> None:
    """INV-SIM-10: Palancas Lean (75% + lote 2h + CV²=0.6) recortan Lead Time > 75% frente al colapso al 85%."""
    base = _run_js_engine({"rhoPct": 85, "tsHours": 4.0, "ca2": 1.0, "cs2": 1.0})
    lean = _run_js_engine({"rhoPct": 75, "tsHours": 2.0, "ca2": 0.6, "cs2": 0.6})

    reduction = (base["w"] - lean["w"]) / base["w"] * 100.0
    assert reduction >= 75.0, f"Palancas Lean deben reducir Lead Time >= 75%, obtenido: {reduction:.2f}%"
    assert lean["wq"] < 4.0, f"Espera en cola Lean debe ser < 4h, obtenido: {lean['wq']}"


def test_inv_sim_11_dom_security_and_telemetry_contract() -> None:
    """INV-SIM-11: Cero innerHTML/outerHTML/eval/Function y presencia de los 4 eventos GA4 beacon."""
    html = SHORTCODE_PATH.read_text(encoding="utf-8")
    for forbidden in ("innerHTML", "outerHTML", "eval(", "new Function", "document.write"):
        assert forbidden not in html, f"Patrón inseguro detectado en sim-little-kingman.html: {forbidden}"

    for event_name in ("sim_view", "sim_interact", "sim_preset", "sim_cta_click", "transport_type: 'beacon'"):
        assert event_name in html, f"Falta contrato de telemetría obligatorio: {event_name}"


def test_d5_bilingual_posts_shortcode_and_future_date() -> None:
    """INV-SIM-5 & INV-SIM-6: Paridad ES/EN, shortcode integrado en D5, fecha futura 2026-12-07 intacta."""
    assert SPEC_PATH.exists()
    for path, expected_id in (
        (POST_ES_PATH, 'sim-little-kingman id="simulador-little-kingman"'),
        (POST_EN_PATH, 'sim-little-kingman id="little-kingman-simulator"'),
    ):
        text = path.read_text(encoding="utf-8")
        assert "date: 2026-12-07" in text, f"Fecha futura alterada en {path}"
        assert expected_id in text, f"Falta shortcode '{expected_id}' en {path}"
        social_yaml = yaml.safe_load((path.parent / "social_pack.yaml").read_text(encoding="utf-8"))
        assert isinstance(social_yaml, dict) and len(social_yaml) == 1
