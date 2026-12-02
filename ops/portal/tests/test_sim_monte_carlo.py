"""Suite determinista de contratos para Mini-Simuladores Embebidos (Hito 9.5e · ADR-038 · SPEC-PORTAL-SIM-EMBED)."""

from __future__ import annotations

import gzip
import json
import re
import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
SHORTCODE_PATH = REPO_ROOT / "layouts" / "shortcodes" / "sim-monte-carlo.html"
CSS_PATH = REPO_ROOT / "assets" / "css" / "extended" / "sim-widgets.css"
SPEC_PATH = REPO_ROOT / "specs" / "portal" / "embedded-simulators" / "spec.md"
POST_ES_PATH = REPO_ROOT / "content" / "es" / "posts" / "simulacion-monte-carlo-excel-python-business-cases" / "index.md"
POST_EN_PATH = REPO_ROOT / "content" / "en" / "posts" / "monte-carlo-simulation-excel-python-business-cases" / "index.md"


def _extract_js_block(html: str) -> str:
    match = re.search(r"<script>(.*?)</script>", html, flags=re.DOTALL)
    assert match is not None, "No se encontró bloque <script> en sim-monte-carlo.html"
    return match.group(1)


def _run_js_engine(params: dict) -> dict:
    js_src = _extract_js_block(SHORTCODE_PATH.read_text(encoding="utf-8"))
    harness = (
        "globalThis.window = globalThis;\n"
        "globalThis.document = { readyState: 'complete', querySelectorAll: () => [], getElementById: () => null };\n"
        "globalThis.sessionStorage = { getItem: () => '' };\n"
        + js_src
        + "\nconst res = window.__dlSimMonteCarloEngine.runMonteCarlo("
        + json.dumps(params)
        + ");\n"
        "const { values, ...summary } = res;\n"
        "console.log(JSON.stringify(summary));\n"
    )
    proc = subprocess.run(
        ["node", "-e", harness],
        capture_output=True,
        text=True,
        check=True,
        cwd=str(REPO_ROOT),
    )
    return json.loads(proc.stdout.strip())


def test_inv_sim_1_zero_cdn_and_gzip_weight_budget() -> None:
    """INV-SIM-1: Zero-CDN estricto y payload combinado (shortcode + CSS) <= 15 KB gzip."""
    html = SHORTCODE_PATH.read_text(encoding="utf-8")
    css = CSS_PATH.read_text(encoding="utf-8")

    assert not re.search(r"<script[^>]+src\s*=", html, flags=re.IGNORECASE), "Prohibido cargar scripts externos/CDN."
    assert not re.search(r"<link[^>]+href\s*=\s*['\"]https?://", html, flags=re.IGNORECASE), "Prohibido cargar CSS CDN."
    assert "@import" not in css, "Prohibido @import externo en sim-widgets.css."

    combined_gz = gzip.compress((html + "\n" + css).encode("utf-8"), compresslevel=9)
    assert len(combined_gz) <= 15_360, f"Payload gzip excede 15 KB: {len(combined_gz)} bytes."


def test_inv_sim_2_deterministic_parity_with_numpy_article() -> None:
    """INV-SIM-2: Paridad exacta del motor JS (Mulberry32 + Box-Muller) frente al Caso Base de D6."""
    base = _run_js_engine(
        {
            "capexMean": 250000,
            "capexSd": 42000,
            "cf1Mean": 85000,
            "cf1Sd": 26000,
            "gMeanPct": 12,
            "waccPct": 10,
            "stageGate": False,
            "seed": 42,
            "nSim": 10000,
        }
    )

    assert abs(base["baseNpv"] - 67623.0) <= 2.0, f"VAN base fuera de tolerancia: {base['baseNpv']}"
    assert abs(base["baseIrr"] * 100.0 - 21.2) <= 0.1, f"TIR base fuera de tolerancia: {base['baseIrr'] * 100}"
    assert -78000 <= base["p10"] <= -62000, f"P10 fuera de banda esperada: {base['p10']}"
    assert 62000 <= base["p50"] <= 76000, f"P50 fuera de banda esperada: {base['p50']}"
    assert 205000 <= base["p90"] <= 230000, f"P90 fuera de banda esperada: {base['p90']}"
    loss_pct = base["lossProb"] * 100.0
    assert 23.5 <= loss_pct <= 28.5, f"P(VAN < 0) fuera de banda esperada: {loss_pct:.2f}%"


def test_inv_sim_2b_expanded_smb_and_enterprise_ranges() -> None:
    """INV-SIM-2b (v1.0.1): Rangos ampliados CAPEX 5k-750k €, CF1 1k-300k € y WACC desde 2 % sin clamping distorsionado."""
    html = SHORTCODE_PATH.read_text(encoding="utf-8")
    assert 'min="5000" max="750000"' in html
    assert 'min="1000" max="300000"' in html
    assert 'min="2" max="22"' in html

    small = _run_js_engine(
        {
            "capexMean": 5000,
            "capexSd": 1000,
            "cf1Mean": 2000,
            "cf1Sd": 500,
            "gMeanPct": 10,
            "waccPct": 2,
            "stageGate": False,
            "seed": 42,
            "nSim": 10000,
        }
    )
    assert 3000 <= small["baseNpv"] <= 5000, f"VAN base micro-proyecto inesperado: {small['baseNpv']}"
    assert small["p10"] < small["p50"] < small["p90"], "Percentiles deben ordenarse estrictamente en escala 5k €"
    assert abs(small["p50"] - small["baseNpv"]) < 1000, "Clamping no debe desplazar la mediana en proyectos de 5k €"

    large = _run_js_engine(
        {
            "capexMean": 750000,
            "capexSd": 120000,
            "cf1Mean": 260000,
            "cf1Sd": 60000,
            "gMeanPct": 12,
            "waccPct": 2,
            "stageGate": False,
            "seed": 42,
            "nSim": 10000,
        }
    )
    assert large["baseNpv"] > 400000, f"VAN base corporativo 750k € / WACC 2 % inesperado: {large['baseNpv']}"
    assert large["p10"] < large["p50"] < large["p90"]


def test_inv_sim_3_stage_gate_cuts_downside_tail() -> None:
    """INV-SIM-3: Stage-Gate (90k + 160k €) mejora estrictamente P5 y P10 manteniendo P90 sólido."""
    common = {
        "capexMean": 250000,
        "capexSd": 42000,
        "cf1Mean": 85000,
        "cf1Sd": 26000,
        "gMeanPct": 12,
        "waccPct": 10,
        "seed": 42,
        "nSim": 10000,
    }
    base = _run_js_engine({**common, "stageGate": False})
    sg = _run_js_engine({**common, "stageGate": True})

    assert sg["p5"] > base["p5"] + 15000, f"Stage-Gate debe recortar significativamente la cola P5 ({sg['p5']} vs {base['p5']})"
    assert sg["p10"] > base["p10"], f"Stage-Gate debe mejorar P10 ({sg['p10']} vs {base['p10']})"
    assert sg["p90"] >= 195000, f"Stage-Gate no debe destruir el potencial P90 ({sg['p90']})"
    assert sg["killGateShare"] > 0.05, "Stage-Gate debe activar el Kill Gate en escenarios adversos."


def test_inv_sim_4_dom_security_and_telemetry_contract() -> None:
    """INV-SIM-4: Cero innerHTML/outerHTML/eval/Function y presencia de los 4 eventos GA4 beacon."""
    html = SHORTCODE_PATH.read_text(encoding="utf-8")
    for forbidden in ("innerHTML", "outerHTML", "eval(", "new Function", "document.write"):
        assert forbidden not in html, f"Patrón inseguro detectado en sim-monte-carlo.html: {forbidden}"

    for event_name in ("sim_view", "sim_interact", "sim_preset", "sim_cta_click", "transport_type: 'beacon'"):
        assert event_name in html, f"Falta contrato de telemetría obligatorio: {event_name}"


def test_inv_sim_5_and_6_bilingual_posts_and_future_embargo() -> None:
    """INV-SIM-5 & INV-SIM-6: Paridad ES/EN, shortcode integrado, fecha futura intacta y social_pack válido."""
    assert SPEC_PATH.exists(), "Falta specs/portal/embedded-simulators/spec.md"
    for path, expected_id in (
        (POST_ES_PATH, 'sim-monte-carlo id="simulador-monte-carlo"'),
        (POST_EN_PATH, 'sim-monte-carlo id="monte-carlo-simulator"'),
    ):
        text = path.read_text(encoding="utf-8")
        assert "date: 2026-12-13" in text, f"Fecha futura alterada en {path}"
        assert expected_id in text, f"Falta shortcode '{expected_id}' en {path}"
        social_yaml = yaml.safe_load((path.parent / "social_pack.yaml").read_text(encoding="utf-8"))
        assert isinstance(social_yaml, dict) and len(social_yaml) == 1

    # Verificar que los pseudo-elementos WebKit y Firefox no se combinan en una misma regla CSS
    css = CSS_PATH.read_text(encoding="utf-8")
    assert not re.search(r"::-webkit-slider-[^{]*,[^\{]*::-moz-range-", css), (
        "Modern Web Guidance: prohibido combinar selectores ::-webkit-slider-* y ::-moz-range-* en una misma regla."
    )
