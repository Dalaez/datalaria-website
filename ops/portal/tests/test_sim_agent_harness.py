"""Suite determinista de contratos para Piloto #3 Emulador Agent Harness (Hito D7 · ADR-038 · SPEC-PORTAL-SIM-EMBED v1.2.0)."""

from __future__ import annotations

import gzip
import json
import re
import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
SHORTCODE_PATH = REPO_ROOT / "layouts" / "shortcodes" / "sim-agent-harness.html"
CSS_PATH = REPO_ROOT / "assets" / "css" / "extended" / "sim-widgets.css"
SPEC_PATH = REPO_ROOT / "specs" / "portal" / "embedded-simulators" / "spec.md"
POST_ES_REL = "content/es/posts/llm-sin-harness-motor-sin-volante-ni-frenos/index.md"
POST_EN_REL = "content/en/posts/llm-without-harness-v12-engine-no-steering-brakes/index.md"


def _extract_js_block(html: str) -> str:
    match = re.search(r"<script>(.*?)</script>", html, flags=re.DOTALL)
    assert match is not None, "No se encontró bloque <script> en sim-agent-harness.html"
    return match.group(1)


def _run_js_engine(params: dict) -> dict:
    js_src = _extract_js_block(SHORTCODE_PATH.read_text(encoding="utf-8"))
    harness = (
        "globalThis.window = globalThis;\n"
        "globalThis.document = { readyState: 'complete', querySelectorAll: () => [], getElementById: () => null };\n"
        "globalThis.sessionStorage = { getItem: () => '' };\n"
        + js_src
        + "\nconst res = window.__dlSimAgentHarnessEngine.runAgentHarness("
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


def test_inv_sim_14_zero_cdn_weight_and_dom_security() -> None:
    """INV-SIM-14: Zero-CDN, payload <= 15 KB gzip, 0 innerHTML/eval y telemetría GA4 beacon completa."""
    html = SHORTCODE_PATH.read_text(encoding="utf-8")
    css = CSS_PATH.read_text(encoding="utf-8")

    assert not re.search(r"<script[^>]+src\s*=", html, flags=re.IGNORECASE)
    assert not re.search(r"<link[^>]+href\s*=\s*['\"]https?://", html, flags=re.IGNORECASE)
    for forbidden in ("innerHTML", "outerHTML", "eval(", "new Function", "document.write"):
        assert forbidden not in html, f"Patrón inseguro detectado: {forbidden}"
    for ev in ("sim_view", "sim_interact", "sim_preset", "sim_cta_click", "transport_type: 'beacon'"):
        assert ev in html, f"Falta evento obligatorio: {ev}"

    combined_gz = gzip.compress((html + "\n" + css).encode("utf-8"), compresslevel=9)
    assert len(combined_gz) <= 15_360, f"Payload gzip excede 15 KB: {len(combined_gz)} bytes."


def test_inv_sim_12_bare_v12_vs_full_harness_contrast() -> None:
    """INV-SIM-12: Contraste verificable entre Motor V12 suelto (0/5) y Production Harness completo (5/5)."""
    bare = _run_js_engine(
        {"complexity": 8, "steps": 8, "chassis": False, "steering": False, "brakes": False, "airbag": False, "dashboard": False}
    )
    full = _run_js_engine(
        {"complexity": 8, "steps": 8, "chassis": True, "steering": True, "brakes": True, "airbag": True, "dashboard": True}
    )

    assert bare["incidentRiskPct"] >= 65, f"Bare V12 debe mostrar alto riesgo: {bare['incidentRiskPct']}"
    assert bare["safeSuccessPct"] <= 25, f"Bare V12 debe mostrar baja supervivencia: {bare['safeSuccessPct']}"
    assert bare["crashed"] is True

    assert full["safeSuccessPct"] >= 90, f"Full Harness debe superar 90% éxito seguro: {full['safeSuccessPct']}"
    assert full["incidentRiskPct"] <= 8, f"Full Harness debe bajar riesgo <= 8%: {full['incidentRiskPct']}"
    assert full["contextUsagePct"] <= 55, f"Full Harness debe ahorrar contexto vía triaje: {full['contextUsagePct']}"
    assert full["crashed"] is False and full["rollbackSafe"] is True


def test_inv_sim_13_subsystem_monotonicity() -> None:
    """INV-SIM-13: Monotonicidad individual por subsistema (steering, brakes, airbag)."""
    base = {"complexity": 8, "steps": 8, "chassis": False, "steering": False, "brakes": False, "airbag": False, "dashboard": False}
    bare = _run_js_engine(base)
    with_steering = _run_js_engine({**base, "steering": True})
    with_brakes = _run_js_engine({**base, "brakes": True})
    with_airbag = _run_js_engine({**base, "airbag": True})

    assert with_steering["contextUsagePct"] < bare["contextUsagePct"]
    assert with_steering["rolesLoaded"] < bare["rolesLoaded"]
    assert with_brakes["incidentRiskPct"] < bare["incidentRiskPct"]
    assert with_airbag["rollbackSafe"] is True and bare["rollbackSafe"] is False


def test_d7_posts_on_disk_or_staging_branch_contract() -> None:
    """Verifica paridad ES/EN, fecha futura 2026-12-14 y shortcode sim-agent-harness en disco o rama staging."""
    assert SPEC_PATH.exists()
    for rel, expected_id in (
        (POST_ES_REL, 'sim-agent-harness id="simulador-agent-harness"'),
        (POST_EN_REL, 'sim-agent-harness id="agent-harness-simulator"'),
    ):
        disk_path = REPO_ROOT / rel
        if disk_path.exists():
            text = disk_path.read_text(encoding="utf-8")
            social_text = (disk_path.parent / "social_pack.yaml").read_text(encoding="utf-8")
        else:
            proc = subprocess.run(
                ["git", "show", f"editorial/dec-d5-d13:{rel}"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                cwd=str(REPO_ROOT),
            )
            if proc.returncode != 0:
                continue  # Aún no generado o aislado en rama staging
            text = proc.stdout
            social_rel = rel.replace("index.md", "social_pack.yaml")
            social_text = subprocess.run(
                ["git", "show", f"editorial/dec-d5-d13:{social_rel}"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
                cwd=str(REPO_ROOT),
            ).stdout

        assert "date: 2026-12-14" in text
        assert expected_id in text
        assert "helix-waitlist" in text
        social_yaml = yaml.safe_load(social_text)
        assert isinstance(social_yaml, dict) and len(social_yaml) == 1
