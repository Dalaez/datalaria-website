# -*- coding: utf-8 -*-
"""
ops/growth/build_pack_obs_launch_kit.py
---------------------------------------
Factoría determinista pre-Día D para `pack-obs` (Hito 9.6 [AUTO] · Estreno 2026-12-09).

Cumple estrictamente INV-AUTO-6, INV-MERCATOR-UTM-1, INV-HELIX-WL-4 e INV-PULSE-12:
- Verifica que `pack-obs` permanece embargado (`status: coming`, `checkout_url: '#'`) en `data/pulse/kits.yaml`.
- Genera fuera de `static/` (en `packages/growth/hito_9_6/`):
  1. `visuals/thumb_240x240.png` (240x240 px)
  2. `visuals/slide_01_bom_dag_1600x980.png` (1600x980 px captura real Edge headless del BOM DAG)
  3. `visuals/slide_02_ltb_vs_redesign_1600x980.png` (1600x980 px captura real Edge headless del simulador LTB vs FFF)
  4. `visuals/slide_03_kit_composite_1600x980.png` (copia verificada de `static/images/recursos/obs-preview-en.png`)
  5. `visuals/demo_agentic_radar_20s.gif` (< 5 MB, secuencia animada con Edge headless + Pillow)
  6. `LEMON_SQUEEZY_UPLOAD_CHECKLIST.md` (runbook 4-8 Dic + comando `--activate` del 9 Dic)
  7. `LAUNCH_DAY_EN_COPYS_READY.md` (Product Hunt, Show HN, r/supplychain con fórmulas IEC 62402, LinkedIn Semana 3)
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml
from PIL import Image, ImageDraw

from ops.growth.build_activation_kit import (
    _walk_and_validate_urls,
    validate_utm_url,
)
from ops.obs_kit.visuals_builder import (
    BG_DARK,
    BORDER_DARK,
    CARD_DARK,
    CYAN,
    EMERALD,
    MUTED,
    VIOLET,
    WHITE,
    _draw_badge,
    _draw_radar_icon,
    _get_font,
)

ROOT_DIR = Path(__file__).resolve().parents[2]
KITS_YAML_PATH = ROOT_DIR / "data" / "pulse" / "kits.yaml"
LAUNCH_PACK_PATH = ROOT_DIR / "data" / "growth" / "launch_pack_obs_helix.yaml"
MANIFEST_PATH = ROOT_DIR / "packages" / "obs_kit" / "SHA256_MANIFEST.json"
OBS_APP_DIR = ROOT_DIR / "static" / "apps" / "obs-management"
OBS_PREVIEW_EN_PATH = ROOT_DIR / "static" / "images" / "recursos" / "obs-preview-en.png"
PACKAGE_ZIP_REL = "packages/00_DISTRIBUCION_LEMONSQUEEZY/Datalaria_IEC62402_Obsolescence_LTB_Kit_Dual.zip"
DEFAULT_OUT_DIR = ROOT_DIR / "packages" / "growth" / "hito_9_6"
RELEASE_DATE = "2026-12-09"
MAX_GIF_BYTES = 5 * 1024 * 1024

EDGE_CANDIDATES = (
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path("/usr/bin/microsoft-edge"),
    Path("/usr/bin/chromium"),
)

NODE_CAPTURE_SCRIPT = r"""
const fs = require('fs');
const path = require('path');
const os = require('os');
const { spawn } = require('child_process');

const [edgeExe, baseUrl, outDir] = process.argv.slice(2);
const sleep = ms => new Promise(r => setTimeout(r, ms));

class Cdp {
  constructor(url) {
    this.ws = new WebSocket(url);
    this.id = 0;
    this.cb = new Map();
    this.ready = new Promise(r => this.ws.addEventListener('open', r));
    this.ws.addEventListener('message', ev => {
      const m = JSON.parse(ev.data);
      if (m.id && this.cb.has(m.id)) {
        this.cb.get(m.id)(m);
        this.cb.delete(m.id);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    this.ws.send(JSON.stringify({ id, method, params }));
    return new Promise((res, rej) =>
      this.cb.set(id, m => (m.error ? rej(new Error(m.error.message)) : res(m.result)))
    );
  }
}

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const port = 9400 + Math.floor(Math.random() * 400);
  const udd = fs.mkdtempSync(path.join(os.tmpdir(), 'dl-obs-edge-'));
  const proc = spawn(
    edgeExe,
    [
      `--remote-debugging-port=${port}`,
      `--user-data-dir=${udd}`,
      '--headless=new',
      '--no-first-run',
      '--no-default-browser-check',
      '--hide-scrollbars',
      'about:blank',
    ],
    { stdio: 'ignore' }
  );

  let target = null;
  for (let i = 0; i < 60 && !target; i++) {
    await sleep(250);
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
      target = list.find(t => t.type === 'page');
    } catch {}
  }
  if (!target) {
    proc.kill();
    throw new Error('Could not connect to Edge CDP');
  }

  try {
    const cdp = new Cdp(target.webSocketDebuggerUrl);
    await cdp.ready;
    await Promise.all([
      cdp.send('Page.enable'),
      cdp.send('Runtime.enable'),
    ]);
    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width: 1600,
      height: 980,
      deviceScaleFactor: 1,
      mobile: false,
    });

    await cdp.send('Page.navigate', { url: baseUrl });
    await sleep(1600);
    const shot1 = await cdp.send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(outDir, 'frame_cockpit.png'), Buffer.from(shot1.data, 'base64'));

    await cdp.send('Runtime.evaluate', {
      expression: "document.querySelector('button[data-view=\"simulator\"]').click();",
    });
    await sleep(900);
    const shot2 = await cdp.send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(outDir, 'slide_01_bom_dag_1600x980.png'), Buffer.from(shot2.data, 'base64'));

    await cdp.send('Runtime.evaluate', {
      expression: "document.querySelector('button[data-view=\"ltb\"]').click();",
    });
    await sleep(900);
    const shot3 = await cdp.send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(outDir, 'slide_02_ltb_vs_redesign_1600x980.png'), Buffer.from(shot3.data, 'base64'));
  } finally {
    proc.kill();
    try {
      fs.rmSync(udd, { recursive: true, force: true });
    } catch {}
  }
})();
"""


def _configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            try:
                reconf(encoding="utf-8", errors="replace")
            except Exception:
                pass


def assert_pack_obs_embargo(kits_path: Path = KITS_YAML_PATH, out_dir: Optional[Path] = None) -> Dict[str, Any]:
    """Garantiza INV-AUTO-6: pack-obs permanece en status=coming y checkout_url='#' antes del 2026-12-09."""
    if out_dir is not None:
        resolved_out = out_dir.resolve()
        static_dir = (ROOT_DIR / "static").resolve()
        if static_dir == resolved_out or static_dir in resolved_out.parents:
            raise ValueError(f"Violación firewall static/ (Constitución Art. 2): {resolved_out}")

    kits_doc = yaml.safe_load(kits_path.read_text(encoding="utf-8"))
    kits = kits_doc.get("kits") or []
    pack_obs = next((k for k in kits if isinstance(k, dict) and k.get("id") == "pack-obs"), None)
    if pack_obs is None:
        raise ValueError("No se encontró 'pack-obs' en data/pulse/kits.yaml.")
    if str(pack_obs.get("status")) != "coming":
        raise ValueError(f"Violación INV-AUTO-6: pack-obs debe estar en status='coming' (actual: {pack_obs.get('status')}).")
    if str(pack_obs.get("checkout_url")) != "#":
        raise ValueError(f"Violación INV-AUTO-6: pack-obs checkout_url debe ser '#' antes del 9 Dic.")
    if str(pack_obs.get("publish_date")) != RELEASE_DATE:
        raise ValueError(f"pack-obs publish_date inesperado: {pack_obs.get('publish_date')} != {RELEASE_DATE}")
    return pack_obs


def build_thumb_240x240(output_path: Path) -> Path:
    """Genera miniatura Product Hunt 240x240 px (emblema oscuro Agentic Radar)."""
    w, h = 240, 240
    canvas = Image.new("RGB", (w, h), BG_DARK)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, w, 6], fill=CYAN)
    draw.rounded_rectangle([8, 12, w - 8, h - 8], radius=24, fill=CARD_DARK, outline=BORDER_DARK, width=2)
    _draw_radar_icon(draw, 120, 96, 56)

    f_title = _get_font(20, bold=True)
    f_sub = _get_font(14, bold=True)
    title = "AGENTIC RADAR"
    sub = "IEC 62402 · LTB"
    tb = draw.textbbox((0, 0), title, font=f_title)
    sb = draw.textbbox((0, 0), sub, font=f_sub)
    draw.text(((w - (tb[2] - tb[0])) // 2, 168), title, fill=WHITE, font=f_title)
    draw.text(((w - (sb[2] - sb[0])) // 2, 196), sub, fill=CYAN, font=f_sub)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output_path, format="PNG", optimize=True)
    return output_path


def _build_offline_placeholder_slide(output_path: Path, title: str, subtitle: str, badge: str) -> Path:
    """Fallback determinista solo cuando se invoca `--skip-browser` en tests offline."""
    w, h = 1600, 980
    canvas = Image.new("RGB", (w, h), BG_DARK)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, w, 8], fill=CYAN)
    draw.rounded_rectangle([48, 48, w - 48, h - 48], radius=16, fill=CARD_DARK, outline=BORDER_DARK, width=2)
    _draw_radar_icon(draw, 130, 140, 40)
    f_t = _get_font(42, bold=True)
    f_s = _get_font(24, bold=False)
    f_b = _get_font(18, bold=True)
    draw.text((200, 104), title, fill=WHITE, font=f_t)
    draw.text((200, 160), subtitle, fill=MUTED, font=f_s)
    _draw_badge(draw, 200, 220, badge, CYAN, BG_DARK, f_b)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output_path, format="PNG", optimize=True)
    return output_path


class _QuietHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return


def _find_edge_exe() -> Optional[Path]:
    for cand in EDGE_CANDIDATES:
        if cand.is_file():
            return cand
    return None


def capture_cockpit_screenshots(visuals_dir: Path, *, skip_browser: bool = False) -> Tuple[Path, Path, Path]:
    """Captura vistas reales 1600x980 del Cockpit Agentic Radar v2.0 con Edge headless + CDP."""
    cockpit_frame = visuals_dir / "_tmp_frame_cockpit.png"
    slide_01 = visuals_dir / "slide_01_bom_dag_1600x980.png"
    slide_02 = visuals_dir / "slide_02_ltb_vs_redesign_1600x980.png"

    if skip_browser:
        _build_offline_placeholder_slide(
            cockpit_frame,
            "Agentic Radar v2.0 · Executive Risk Cockpit",
            "PDN/EOL Crisis Triggered · Margin at Risk EUR 33,850",
            "ZERO-CDN SANDBOX",
        )
        _build_offline_placeholder_slide(
            slide_01,
            "Multilevel BOM DAG Explorer · IEC 62402",
            "Cycle-safe upward graph traversal from EOL component to affected SKUs",
            "SLIDE 01 · BOM DAG",
        )
        _build_offline_placeholder_slide(
            slide_02,
            "Last Time Buy (LTB) vs. FFF Redesign Simulator",
            "WACC carrying cost + bridge safety stock SS_LTB after freezing APICS ROP",
            "SLIDE 02 · LTB VS FFF",
        )
        return cockpit_frame, slide_01, slide_02

    edge_exe = _find_edge_exe()
    if edge_exe is None:
        raise RuntimeError("No se encontró Microsoft Edge para capturar los visuales reales de Agentic Radar.")
    if not (OBS_APP_DIR / "index.html").is_file():
        raise FileNotFoundError(f"No existe {OBS_APP_DIR / 'index.html'}")

    handler = functools.partial(_QuietHTTPHandler, directory=str(OBS_APP_DIR))
    socketserver.TCPServer.allow_reuse_address = True
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    try:
        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            script_path = tmp_path / "capture_obs.cjs"
            script_path.write_text(NODE_CAPTURE_SCRIPT, encoding="utf-8")
            url = f"http://127.0.0.1:{port}/index.html?lang=en&scenario=ltb-crisis"
            proc = subprocess.run(
                ["node", str(script_path), str(edge_exe), url, str(tmp_path)],
                capture_output=True,
                text=True,
                timeout=90,
                check=False,
            )
            if proc.returncode != 0:
                raise RuntimeError(f"Edge CDP capture falló: {proc.stderr or proc.stdout}")

            shutil.copy2(tmp_path / "frame_cockpit.png", cockpit_frame)
            shutil.copy2(tmp_path / "slide_01_bom_dag_1600x980.png", slide_01)
            shutil.copy2(tmp_path / "slide_02_ltb_vs_redesign_1600x980.png", slide_02)
    finally:
        httpd.shutdown()
        httpd.server_close()

    return cockpit_frame, slide_01, slide_02


def _annotate_gif_frame(img_path: Path, step_pill: str, caption: str, size: Tuple[int, int] = (1120, 686)) -> Image.Image:
    """Escala captura 1600x980 manteniendo ratio e inyecta banda inferior limpia de paso."""
    w, h = size
    bar_h = 52
    img = Image.open(img_path).convert("RGB").resize((w, h - bar_h), Image.Resampling.LANCZOS)
    frame = Image.new("RGB", (w, h), BG_DARK)
    frame.paste(img, (0, 0))
    draw = ImageDraw.Draw(frame)
    draw.rectangle([0, h - bar_h, w, h], fill=CARD_DARK)
    draw.line([0, h - bar_h, w, h - bar_h], fill=CYAN, width=2)
    f_badge = _get_font(15, bold=True)
    f_cap = _get_font(18, bold=True)
    next_x = _draw_badge(draw, 16, h - bar_h + 11, step_pill, CYAN, BG_DARK, f_badge)
    draw.text((next_x + 6, h - bar_h + 15), caption, fill=WHITE, font=f_cap)
    return frame


def build_demo_gif(
    *,
    cockpit_frame: Path,
    slide_01: Path,
    slide_02: Path,
    slide_03: Path,
    output_path: Path,
) -> Path:
    """Ensambla GIF demo animado (~17.5s, < 5 MB) a partir de las capturas reales."""
    steps = [
        (cockpit_frame, "STEP 1/4 · PDN ALERT", "EOL Notice Detected: Deduplicated Margin at Risk & IEC 62402 Score"),
        (slide_01, "STEP 2/4 · BOM DAG", "Cycle-Safe Multilevel BOM Traversal from Discontinued MPN to End SKUs"),
        (slide_02, "STEP 3/4 · LTB VS FFF", "Deterministic Last Time Buy vs. FFF Redesign CAPEX & SS_LTB Bridge"),
        (slide_03, "STEP 4/4 · KIT DEC 9", "5-Sheet Zero-VBA Excel + PostgreSQL RLS Blueprint + 5-Page PDF Playbook"),
    ]
    pal_frames: List[Image.Image] = []
    for path, pill, caption in steps:
        rgb = _annotate_gif_frame(path, pill, caption)
        pal_frames.append(rgb.quantize(colors=128, method=Image.Quantize.MEDIANCUT))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    pal_frames[0].save(
        output_path,
        save_all=True,
        append_images=pal_frames[1:],
        duration=[3500, 4000, 4500, 4500],
        loop=0,
        optimize=True,
    )
    if output_path.stat().st_size >= MAX_GIF_BYTES:
        raise ValueError(f"GIF excede 5 MB: {output_path.stat().st_size} bytes")
    return output_path


def _render_lemon_squeezy_checklist(manifest: Dict[str, Any]) -> str:
    zip_sha = manifest.get("zip_sha256", "PENDING")
    zip_size = int(manifest.get("zip_size_bytes", 0))
    zip_mb = zip_size / (1024 * 1024) if zip_size else 0.0
    return "\n".join(
        [
            "# 🍋 Checklist de Subida a Lemon Squeezy & Día D — `pack-obs` (`2026-12-09`)",
            "",
            "> **Producto:** IEC 62402 Obsolescence, BOM Risk & LTB Decision Kit (`id: pack-obs` · `v2.0.0`)",
            f"> **Ventana de preparación en tienda:** `4 – 8 Dic 2026` (mantener producto en *Draft / Unlisted* o sin enlazar en producción hasta el `2026-12-09` bajo `INV-AUTO-6`)",
            f"> **Archivo ZIP exacto:** `{PACKAGE_ZIP_REL}` (`{zip_mb:.2f} MB` · `{zip_size}` bytes)",
            f"> **SHA-256 verificado:** `{zip_sha}`",
            "",
            "## 1. Configuración del Producto en Lemon Squeezy (`4 – 8 Dic`)",
            "1. **Título (EN-first):** `IEC 62402 Obsolescence, BOM Risk & LTB Decision Kit (Dual ES/EN)`",
            "2. **Precio y Variantes:**",
            "   - **Variante 1 — Individual / Single Team Seat:** `19 €` Early-Bird (comparativa tachada `39 €`).",
            "   - **Variante 2 — Team License (5 seats):** `99 €` pago único (factura B2B / VIES deducible).",
            "   - **Variante 3 — Corporate / PMO License (20 seats):** `149 €` pago único.",
            "3. **Archivo descargable:** Subir `" + PACKAGE_ZIP_REL + "` y verificar checksum SHA-256.",
            "4. **Visuales de tienda:**",
            "   - Portada principal: `packages/00_DISTRIBUCION_LEMONSQUEEZY/Images/Obsolescence_IEC62402_Cover_1200x750_EN.png`",
            "   - Portada cuadrada: `packages/00_DISTRIBUCION_LEMONSQUEEZY/Images_Square/Obsolescence_IEC62402.png`",
            "   - Galería: `packages/growth/hito_9_6/visuals/slide_03_kit_composite_1600x980.png`",
            "5. **Reglas de Cupón y Webhook (`Hito 9.5`):**",
            "   - Confirmar que `pack-obs` sigue **EXCLUIDO** de `UPGRADE20` (`DATALARIA-UPGRADE20`) hasta el lanzamiento oficial del `9 Dic`.",
            "   - Confirmar webhook `order_created` → `https://datalaria.com/.netlify/functions/lemonsqueezy-webhook` activo hacia listas Brevo `Buyers ES` / `Buyers EN`.",
            "",
            "## 2. Activación Exacta el Día D (`Miércoles 2026-12-09`)",
            "Copiar la URL pública de checkout de Lemon Squeezy (ej. `https://datalaria.lemonsqueezy.com/checkout/buy/<UUID>?embed=1`) y ejecutar en orden:",
            "```powershell",
            'python -m ops.obs_kit.build_kit --activate --checkout-url "https://datalaria.lemonsqueezy.com/checkout/buy/<UUID>?embed=1"',
            "python -m ops.pulse.build_index",
            "python -m ops.pulse.publish_public",
            "python -m ops.pulse.impact_analyzer",
            "hugo --renderToMemory",
            "```",
            "Después hacer `git commit` + `git push origin main` y verificar `HTTP 200` en `/en/resources/#pack-obs` y `/es/recursos/#pack-obs`.",
            "",
        ]
    )


def _render_launch_day_copys(launch_doc: Dict[str, Any]) -> str:
    ph = next(p for p in launch_doc["product_hunt"] if p["product_id"] == "pack-obs")
    hn = next(p for p in launch_doc["hacker_news_show_hn"] if p["product_id"] == "pack-obs")
    rd = next(p for p in launch_doc["reddit_niche_playbooks"] if p["product_id"] == "pack-obs")
    wk3 = next(w for w in launch_doc["linkedin_company_4week_plan"]["weeks"] if int(w["week"]) == 3)

    reddit_body = "\n".join(
        [
            f"### Title: {rd['post_title']}",
            "",
            "**Body (copy-paste ready — inline formulas per r/supplychain anti-spam protocol):**",
            "",
            "```text",
            "Standard APICS Safety Stock and Reorder Point (ROP) formulas assume continuous replenishment from an active supplier:",
            "",
            "  SS = Z * sqrt(L * sigma_d^2 + d_bar^2 * sigma_L^2)",
            "  ROP = (d_bar * L) + SS",
            "",
            "The moment a supplier sends a Product Discontinuation Notice (PDN) or End-of-Life (EOL) alert, replenishment freezes. ROP stops working because there is no next order cycle — your decision becomes a one-shot CAPEX trade-off between Last Time Buy (LTB) and a Form-Fit-Function (FFF) engineering redesign.",
            "",
            "Here is the deterministic model we codified under IEC 62402 (no LLM guesswork on math):",
            "",
            "1) Cycle-Safe Multilevel BOM Exposure & IEC 62402 Criticality (0-100):",
            "   - Traverse BOM edges upward from discontinued MPN -> internal PNs -> subassemblies -> finished SKUs using a visited-set guard to prevent cyclic BOM loops.",
            "   - Criticality Score = 0.40 * S_lifecycle + 0.35 * S_aml + 0.25 * S_margin",
            "     where S_lifecycle in {Obsolete: 100, EOL: 85, NRND: 55, Active: 10},",
            "     S_aml = 100 (0 alternate sources), 50 (1 alternate), 15 (2+ alternates),",
            "     and S_margin scales deduplicated finished-SKU gross margin at risk.",
            "",
            "2) Bridge Safety Stock After Freezing ROP (horizon H = T_redesign + L_mfg):",
            "   - SS_LTB = Z_alpha * (CV_d * d_bar) * sqrt(T_redesign + L_mfg)",
            "   - Q_LTB  = max(0, ceil(d_bar * (T_redesign + L_mfg) + SS_LTB - I_0))",
            "",
            "3) Total Cost Comparison (LTB Working Capital + WACC Carry vs. FFF Redesign CAPEX):",
            "   - TC_LTB = (Q_LTB * P_LTB) * (1 + (WACC / 2) * (T_redesign / 12))",
            "   - TC_FFF = NRE_redesign + (d_bar * (T_redesign + L_mfg) * P_FFF) + max(0, T_redesign - I_0 / d_bar) * Margin_at_Risk_monthly",
            "",
            "Decision rule:",
            "- If TC_FFF < TC_LTB and stock gap = 0 -> REDESIGN_FFF",
            "- If gap > 0 but base FFF < TC_LTB -> HYBRID_BRIDGE (partial LTB covering only the redesign gap)",
            "- Otherwise -> EXECUTE_LTB",
            "",
            "Maturity vs. EOL Quick Comparison:",
            "| Phase      | Standard   | Replenishment | Trigger | Key Metric       |",
            "| Maturity   | APICS ROP  | Continuous    | ROP     | Working Capital  |",
            "| PDN / EOL  | IEC 62402  | Frozen (0)    | PDN     | TC_LTB vs TC_FFF |",
            "",
            "If you want to stress-test your own BOM or compare LTB vs. FFF numbers interactively, I built a free, zero-login browser simulator (<45 KB Zero-CDN) that runs 100% client-side:",
            f"{rd['sandbox_url']}",
            "",
            "Happy to share the edge cases we hit with multi-SKU shared components and cyclic BOMs.",
            "```",
        ]
    )

    lines = [
        "# 🚀 Día D `pack-obs` (`2026-12-09`) — Copys EN-First Listos para Ejecutar (Hito 9.6)",
        "",
        f"> **Embargo (`INV-AUTO-6`):** NO publicar Product Hunt, Show HN, `r/supplychain` ni el post de lanzamiento LinkedIn antes del **`2026-12-09`**.",
        "",
        "## 1. Product Hunt (EN-First)",
        f"- **Tagline:** `{ph['tagline']}`",
        f"- **Launch URL (UTM `ADR-033`):** `{ph['launch_url']}`",
        f"- **Topics:** `{', '.join(ph['topics'])}`",
        "- **Visuales generados en `packages/growth/hito_9_6/visuals/`:**",
        "  - Thumbnail `240×240`: `thumb_240x240.png`",
        "  - Slide 1 `1600×980`: `slide_01_bom_dag_1600x980.png`",
        "  - Slide 2 `1600×980`: `slide_02_ltb_vs_redesign_1600x980.png`",
        "  - Slide 3 `1600×980`: `slide_03_kit_composite_1600x980.png`",
        "  - Demo GIF `< 5 MB`: `demo_agentic_radar_20s.gif`",
        "- **Description:**",
        "```text",
        ph["description"].strip(),
        "```",
        "- **Maker First Comment:**",
        "```text",
        ph["maker_first_comment"].strip(),
        "```",
        "",
        "## 2. Hacker News — Show HN (EN-First)",
        f"- **Title:** `{hn['title']}`",
        f"- **URL (UTM `ADR-033`):** `{hn['url']}`",
        "- **First Technical Comment:**",
        "```text",
        hn["first_comment_technical"].strip(),
        "```",
        "",
        "## 3. Reddit `r/supplychain` (Protocolo Anti-Spam con Fórmulas Inline)",
        reddit_body,
        "",
        f"## 4. LinkedIn Página de Empresa — {wk3['theme']}",
        "",
    ]

    for post in wk3["posts"]:
        lines.append(f"### {post['day']} · `{post['lang'].upper()}` · Slot `{post.get('scheduled_slot', 'TBD')}`")
        if post.get("embargo_note"):
            lines.append(f"- **⚠️ Embargo:** {post['embargo_note']}")
        if post.get("recommended_visual"):
            lines.append(f"- **Visual recomendado:** `{post['recommended_visual']}`")
        lines.append(f"- **CTA UTM:** `{post['cta_url']}`")
        lines.append("")
        lines.append("```text")
        lines.append(str(post.get("full_post") or post["hook"]).strip())
        lines.append("```")
        lines.append("")

    return "\n".join(lines)


def build_pack_obs_launch_kit(
    *,
    kits_path: Path = KITS_YAML_PATH,
    launch_pack_path: Path = LAUNCH_PACK_PATH,
    manifest_path: Path = MANIFEST_PATH,
    out_dir: Path = DEFAULT_OUT_DIR,
    skip_browser: bool = False,
) -> Dict[str, Any]:
    """Valida embargo y UTMs, genera visuales reales + GIF y compila runbooks de Hito 9.6."""
    assert_pack_obs_embargo(kits_path, out_dir=out_dir)

    launch_raw = launch_pack_path.read_text(encoding="utf-8")
    if "mailto:" in launch_raw.lower():
        raise ValueError("Violación INV-HELIX-WL-4: detectado 'mailto:' en launch_pack_obs_helix.yaml.")
    launch_doc = yaml.safe_load(launch_raw)
    _walk_and_validate_urls(launch_doc, "launch_pack_obs_helix")

    wk3 = next(w for w in launch_doc["linkedin_company_4week_plan"]["weeks"] if int(w["week"]) == 3)
    for p in wk3["posts"]:
        if not str(p.get("full_post") or "").strip():
            raise ValueError(f"Falta full_post en LinkedIn Semana 3 ({p.get('day')}).")
        validate_utm_url(p["cta_url"], f"linkedin_wk3_{p.get('day')}")

    out_dir.mkdir(parents=True, exist_ok=True)
    visuals_dir = out_dir / "visuals"
    visuals_dir.mkdir(parents=True, exist_ok=True)

    thumb_path = build_thumb_240x240(visuals_dir / "thumb_240x240.png")
    cockpit_frame, slide_01, slide_02 = capture_cockpit_screenshots(visuals_dir, skip_browser=skip_browser)

    slide_03 = visuals_dir / "slide_03_kit_composite_1600x980.png"
    if OBS_PREVIEW_EN_PATH.is_file():
        shutil.copy2(OBS_PREVIEW_EN_PATH, slide_03)
    elif skip_browser:
        _build_offline_placeholder_slide(
            slide_03,
            "IEC 62402 Obsolescence, BOM Risk & LTB Kit",
            "5-Sheet Zero-VBA Excel + PostgreSQL RLS Blueprint + 5-Page PDF",
            "SLIDE 03 · KIT COMPOSITE",
        )
    else:
        raise FileNotFoundError(f"Falta {OBS_PREVIEW_EN_PATH}")

    gif_path = build_demo_gif(
        cockpit_frame=cockpit_frame,
        slide_01=slide_01,
        slide_02=slide_02,
        slide_03=slide_03,
        output_path=visuals_dir / "demo_agentic_radar_20s.gif",
    )
    if cockpit_frame.exists():
        cockpit_frame.unlink()

    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}
    checklist_path = out_dir / "LEMON_SQUEEZY_UPLOAD_CHECKLIST.md"
    checklist_path.write_text(_render_lemon_squeezy_checklist(manifest), encoding="utf-8")

    copys_path = out_dir / "LAUNCH_DAY_EN_COPYS_READY.md"
    copys_path.write_text(_render_launch_day_copys(launch_doc), encoding="utf-8")

    return {
        "out_dir": out_dir.as_posix(),
        "thumb": thumb_path.name,
        "slides": [slide_01.name, slide_02.name, slide_03.name],
        "gif": gif_path.name,
        "gif_bytes": gif_path.stat().st_size,
        "checklist": checklist_path.name,
        "copys": copys_path.name,
    }


def main(argv: Optional[List[str]] = None) -> int:
    _configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="Compila el paquete pre-Día D de pack-obs (Hito 9.6 [AUTO]).")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--skip-browser", action="store_true", help="Usa placeholders offline en lugar de Edge headless.")
    args = parser.parse_args(argv)
    try:
        res = build_pack_obs_launch_kit(out_dir=args.out_dir, skip_browser=args.skip_browser)
        print(
            f"[HITO 9.6 PACK-OBS KIT] OK -> {res['out_dir']} | "
            f"thumb={res['thumb']}, slides={len(res['slides'])}, "
            f"gif={res['gif']} ({res['gif_bytes']} bytes)"
        )
        return 0
    except Exception as exc:
        print(f"[HITO 9.6 PACK-OBS KIT ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
