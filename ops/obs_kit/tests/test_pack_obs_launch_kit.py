# -*- coding: utf-8 -*-
"""Tests deterministas de integridad y embargo INV-AUTO-6 para el kit pre-Día D `pack-obs` (Hito 9.6)."""

from __future__ import annotations

from pathlib import Path

from PIL import Image
import yaml

from ops.growth.build_activation_kit import validate_utm_url
from ops.growth.build_pack_obs_launch_kit import (
    DEFAULT_OUT_DIR,
    KITS_YAML_PATH,
    LAUNCH_PACK_PATH,
    assert_pack_obs_embargo,
    build_pack_obs_launch_kit,
)

REPO_ROOT = Path(__file__).resolve().parents[3]


def test_pack_obs_embargo_remains_locked_in_kits_yaml() -> None:
    """INV-AUTO-6: Antes del 2026-12-09 pack-obs debe seguir status=coming y checkout_url='#'."""
    pack_obs = assert_pack_obs_embargo(KITS_YAML_PATH, out_dir=DEFAULT_OUT_DIR)
    assert pack_obs["status"] == "coming"
    assert pack_obs["checkout_url"] == "#"
    assert str(pack_obs["publish_date"]) == "2026-12-09"


def test_linkedin_week3_has_full_posts_and_valid_utms() -> None:
    """INV-MERCATOR-UTM-1 / INV-HELIX-WL-4: Semana 3 completa con UTMs válidos y cero mailto:."""
    raw = LAUNCH_PACK_PATH.read_text(encoding="utf-8")
    assert "mailto:" not in raw.lower()
    doc = yaml.safe_load(raw)
    wk3 = next(w for w in doc["linkedin_company_4week_plan"]["weeks"] if int(w["week"]) == 3)
    assert len(wk3["posts"]) == 3
    for post in wk3["posts"]:
        assert str(post.get("full_post") or "").strip(), f"Falta full_post en {post['day']}"
        validate_utm_url(post["cta_url"], f"wk3_{post['day']}")


def test_build_pack_obs_launch_kit_offline_contract(tmp_path: Path) -> None:
    """Genera visuales, GIF < 5 MB y runbooks completos en tmp_path sin tocar static/."""
    out = tmp_path / "hito_9_6"
    res = build_pack_obs_launch_kit(out_dir=out, skip_browser=True)
    assert res["gif_bytes"] < 5 * 1024 * 1024

    visuals = out / "visuals"
    with Image.open(visuals / "thumb_240x240.png") as im:
        assert im.size == (240, 240)
    for slide_name in (
        "slide_01_bom_dag_1600x980.png",
        "slide_02_ltb_vs_redesign_1600x980.png",
        "slide_03_kit_composite_1600x980.png",
    ):
        with Image.open(visuals / slide_name) as im:
            assert im.size == (1600, 980)
    with Image.open(visuals / "demo_agentic_radar_20s.gif") as gif:
        assert getattr(gif, "is_animated", False) is True
        assert getattr(gif, "n_frames", 1) >= 4

    checklist = (out / "LEMON_SQUEEZY_UPLOAD_CHECKLIST.md").read_text(encoding="utf-8")
    assert "--activate --checkout-url" in checklist
    assert "Datalaria_IEC62402_Obsolescence_LTB_Kit_Dual.zip" in checklist
    assert "UPGRADE20" in checklist

    copys = (out / "LAUNCH_DAY_EN_COPYS_READY.md").read_text(encoding="utf-8")
    assert "SS_LTB" in copys
    assert "TC_LTB" in copys
    assert "TC_FFF" in copys
    assert "0.40 * S_lifecycle" in copys
    assert "r/supplychain" in copys
    assert "Publish ONLY on or after 2026-12-09" in copys


def test_static_contains_no_growth_or_hito_9_6_leaks() -> None:
    """Firewall static/: ningún artefacto de packages/growth debe existir bajo static/."""
    static_dir = REPO_ROOT / "static"
    for bad in ("hito_9_6", "LEMON_SQUEEZY_UPLOAD_CHECKLIST.md", "LAUNCH_DAY_EN_COPYS_READY.md"):
        assert not list(static_dir.rglob(bad)), f"Fuga detectada en static/: {bad}"
