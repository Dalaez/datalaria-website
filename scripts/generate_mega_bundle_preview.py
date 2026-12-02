#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_mega_bundle_preview.py
===============================
Genera las capturas compuestas de alta resolución (1600x980 px) del
Mega Bundle Total (Las 3 Suites Ejecutivas · 13 Packs) en español e inglés,
verificando el contenido real en:
  packages/Executive_Decision_MEGA_BUNDLE_3_Suites_Complete_Dual/

Salidas:
- content/es/posts/executive-decision-packs-framework-cuantitativo/preview-pack.png
- content/en/posts/executive-decision-packs-quantitative-framework/preview-pack.png
- static/images/recursos/mega-bundle-preview-es.png
- static/images/recursos/mega-bundle-preview-en.png
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


PACKAGE_ROOT = Path("packages/Executive_Decision_MEGA_BUNDLE_3_Suites_Complete_Dual")


def get_font(size, bold=False):
    font_name = "segoeuib.ttf" if bold else "segoeui.ttf"
    alt_name = "arialbd.ttf" if bold else "arial.ttf"
    path = os.path.join(r"C:\Windows\Fonts", font_name)
    if os.path.exists(path):
        return ImageFont.truetype(path, int(size))
    alt_path = os.path.join(r"C:\Windows\Fonts", alt_name)
    if os.path.exists(alt_path):
        return ImageFont.truetype(alt_path, int(size))
    return ImageFont.load_default()


def count_package_assets():
    """Verify actual .xlsx, .pptx, and .pdf counts in the dual Mega Bundle package."""
    es_dir = PACKAGE_ROOT / "01_VERSION_ESPANOL"
    en_dir = PACKAGE_ROOT / "02_ENGLISH_VERSION"
    counts = {}
    for key, d in (("es", es_dir), ("en", en_dir)):
        if not d.exists():
            raise FileNotFoundError(f"Missing Mega Bundle directory: {d}")
        counts[key] = {
            "xlsx": len(list(d.rglob("*.xlsx"))),
            "pptx": len(list(d.rglob("*.pptx"))),
            "pdf": len(list(d.rglob("*.pdf"))),
        }
    return counts


def draw_window_header(draw, x, y, w, h, title, bg_color, font, badge_text=None, f_badge=None, badge_fg=(52, 211, 153)):
    draw.rounded_rectangle([x, y, x + w, y + h + 8], radius=8, fill=bg_color)
    draw.rectangle([x, y + h - 4, x + w, y + h], fill=bg_color)
    r = 4
    cy = y + h // 2
    draw.ellipse([x + 12 - r, cy - r, x + 12 + r, cy + r], fill=(255, 95, 86))
    draw.ellipse([x + 26 - r, cy - r, x + 26 + r, cy + r], fill=(255, 189, 46))
    draw.ellipse([x + 40 - r, cy - r, x + 40 + r, cy + r], fill=(39, 201, 63))
    bbox = font.getbbox(title)
    th = bbox[3] - bbox[1]
    draw.text((x + 54, cy - th // 2 - 2), title, font=font, fill=(255, 255, 255))
    if badge_text and f_badge:
        pb_box = f_badge.getbbox(badge_text)
        pw = pb_box[2] - pb_box[0] + 14
        draw.rounded_rectangle([x + w - pw - 8, y + 5, x + w - 8, y + h - 5], radius=4, fill=(15, 23, 42))
        draw.text((x + w - pw - 1, y + 7), badge_text, font=f_badge, fill=badge_fg)


def generate_mega_bundle_preview(lang="es"):
    is_es = (lang == "es")
    counts = count_package_assets()
    total_xlsx = counts["es"]["xlsx"] + counts["en"]["xlsx"]
    total_pptx = counts["es"]["pptx"] + counts["en"]["pptx"]
    total_pdf = counts["es"]["pdf"] + counts["en"]["pdf"]
    total_files = total_xlsx + total_pptx + total_pdf

    W, H = 1600, 980
    im = Image.new("RGB", (W, H), (11, 17, 32))
    draw = ImageDraw.Draw(im)

    draw.rounded_rectangle([15, 15, W - 15, H - 15], radius=16, outline=(30, 41, 59), width=2)

    f_badge = get_font(12, bold=True)
    f_title = get_font(25, bold=True)
    f_subtitle = get_font(12.5, bold=False)
    f_pill = get_font(11.5, bold=True)
    f_win_title = get_font(12, bold=True)
    f_win_badge = get_font(10.5, bold=True)
    f_card_b = get_font(12, bold=True)
    f_card_r = get_font(11, bold=False)
    f_price_big = get_font(26, bold=True)
    f_footer = get_font(11, bold=False)
    f_footer_b = get_font(11, bold=True)

    # 1. HEADER (y = 26 .. 108)
    badge_text = (
        f"MEGA BUNDLE TOTAL • LAS 3 SUITES EJECUTIVAS ({total_files} ARCHIVOS BILINGÜES ES+EN)"
        if is_es else
        f"TOTAL MEGA BUNDLE • ALL 3 EXECUTIVE SUITES ({total_files} BILINGUAL ES+EN FILES)"
    )
    b_box = f_badge.getbbox(badge_text)
    bw = (b_box[2] - b_box[0]) + 24
    draw.rounded_rectangle([40, 26, 40 + bw, 48], radius=6, fill=(15, 36, 58), outline=(56, 189, 248), width=1)
    draw.text((52, 30), badge_text, font=f_badge, fill=(56, 189, 248))

    title_text = (
        "EXECUTIVE DECISION PACKS: COLECCIÓN COMPLETA 3 SUITES (13 EN 1)"
        if is_es else
        "EXECUTIVE DECISION PACKS: COMPLETE 3-SUITE COLLECTION (13-IN-1)"
    )
    draw.text((40, 52), title_text, font=f_title, fill=(248, 250, 252))

    sub_text = (
        "SUITE 01: ESTRATEGIA MBA (5 PACKS)   •   SUITE 02: TOMA DE DECISIONES (3 PACKS)   •   SUITE 03: CONTROL OPERATIVO PMBOK (5 PACKS)"
        if is_es else
        "SUITE 01: MBA STRATEGY (5 PACKS)   •   SUITE 02: DECISION & PRIORITIZATION (3 PACKS)   •   SUITE 03: PMBOK OPERATIONS CONTROL (5 PACKS)"
    )
    draw.text((42, 85), sub_text, font=f_subtitle, fill=(148, 163, 184))

    pills = [
        (f"{total_xlsx} Excel .xlsx + Sheets", (16, 124, 65), (16, 185, 129)),
        (f"{total_pptx} PowerPoint 16:9", (194, 65, 12), (245, 158, 11)),
        (f"{total_pdf} Guías PDF" if is_es else f"{total_pdf} PDF Guides", (30, 58, 138), (59, 130, 246)),
    ]
    px = W - 40
    for label, bg, border in reversed(pills):
        bbox = f_pill.getbbox(label)
        pw = bbox[2] - bbox[0] + 24
        draw.rounded_rectangle([px - pw, 50, px, 78], radius=6, fill=bg, outline=border, width=1)
        draw.text((px - pw + 12, 56), label, font=f_pill, fill=(255, 255, 255))
        px -= (pw + 12)

    # 2. THREE SUITES SIDE-BY-SIDE CAPTURES (y = 118 .. 658)
    suites_meta = [
        {
            "path": f"static/images/recursos/suite-01-preview-{lang}.png",
            "title": "Suite 01 · Estrategia MBA (5 Packs)" if is_es else "Suite 01 · MBA Strategy (5 Packs)",
            "badge": "Val. 28€ · 5 Herramientas" if is_es else "Val. 28€ · 5 Tools",
            "header_col": (185, 28, 28),
            "border_col": (239, 68, 68),
            "tools": "PESTEL · Porter · DAFO-CAME · BCG · McKinsey 3x3" if is_es else "PESTEL · Porter · SWOT-TOWS · BCG · McKinsey 3x3",
            "role": "Posicionamiento macro y techo de CAPEX por unidad" if is_es else "Macro posture and SBU CAPEX allocation ceilings",
        },
        {
            "path": f"static/images/recursos/suite-02-preview-{lang}.png",
            "title": "Suite 02 · Toma de Decisiones (3 Packs)" if is_es else "Suite 02 · Decision Making (3 Packs)",
            "badge": "Val. 20€ · 3 Herramientas" if is_es else "Val. 20€ · 3 Tools",
            "header_col": (180, 83, 9),
            "border_col": (245, 158, 11),
            "tools": "Matriz DAR Veto · RICE/ICE · Business Case VAN/TIR" if is_es else "DAR Veto Matrix · RICE/ICE · DCF NPV/IRR Business Case",
            "role": "Selección sin sesgo HiPPO, backlog y retorno > WACC" if is_es else "Unbiased vendor/tech vetoes, capacity & WACC returns",
        },
        {
            "path": f"static/images/recursos/suite-03-preview-{lang}.png",
            "title": "Suite 03 · Control Operativo PMBOK (5 Packs)" if is_es else "Suite 03 · PMBOK Operations (5 Packs)",
            "badge": "Val. 34€ · 5 Herramientas" if is_es else "Val. 34€ · 5 Tools",
            "header_col": (4, 120, 87),
            "border_col": (16, 185, 129),
            "tools": "RACI FTE · AMFE/FMEA · PERT · EVM Curva S · Stock ROP" if is_es else "RACI FTE · FMEA Risk · 3-Pt PERT · EVM S-Curve · Stock ROP",
            "role": "Gobernanza de carga, buffers Beta, EAC e inventario" if is_es else "FTE load control, Beta buffers, EAC & working capital",
        },
    ]

    grid_x0 = 40
    grid_y0 = 118
    col_gap = 20
    cell_w = (W - 80 - 2 * col_gap) // 3  # 493 px
    cell_h = 540
    header_h = 32
    footer_strip_h = 58

    for idx, sinfo in enumerate(suites_meta):
        cx = grid_x0 + idx * (cell_w + col_gap)
        cy = grid_y0

        draw.rounded_rectangle(
            [cx, cy, cx + cell_w, cy + cell_h],
            radius=10,
            fill=(15, 23, 42),
            outline=sinfo["border_col"],
            width=2,
        )
        draw_window_header(
            draw,
            cx,
            cy,
            cell_w,
            header_h,
            sinfo["title"],
            sinfo["header_col"],
            f_win_title,
            badge_text=sinfo["badge"],
            f_badge=f_win_badge,
            badge_fg=(248, 250, 252),
        )

        if not os.path.exists(sinfo["path"]):
            raise FileNotFoundError(f"Missing suite preview image: {sinfo['path']}")

        src_img = Image.open(sinfo["path"]).convert("RGB")
        # Crop slightly inside outer border to show header + 6/4-panel real captures cleanly
        cropped = src_img.crop((24, 24, 1576, 920))
        target_w = cell_w - 10
        target_h = cell_h - header_h - footer_strip_h - 8
        resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
        im.paste(resized, (cx + 5, cy + header_h + 4))

        # Bottom summary strip inside each suite card
        sy = cy + cell_h - footer_strip_h
        draw.line([(cx + 8, sy), (cx + cell_w - 8, sy)], fill=(51, 65, 85), width=1)
        draw.text((cx + 14, sy + 10), sinfo["tools"], font=f_win_badge, fill=sinfo["border_col"])
        draw.text((cx + 14, sy + 30), sinfo["role"], font=f_card_r, fill=(203, 213, 225))

        draw.rounded_rectangle(
            [cx, cy, cx + cell_w, cy + cell_h],
            radius=10,
            outline=sinfo["border_col"],
            width=2,
        )

    # 3. BOTTOM UNIFIED ARCHITECTURE & COMMERCIAL CONSOLIDATION BAND (y = 678 .. 928)
    bx, by, bw_box, bh_box = 40, 678, W - 80, 248
    draw.rounded_rectangle([bx, by, bx + bw_box, by + bh_box], radius=12, fill=(15, 23, 42), outline=(56, 189, 248), width=2)

    # Left-center: End-to-End Flow + Package Structure
    flow_title = (
        "CADENA DE TRANSMISIÓN EJECUTIVA + ESTRUCTURA REAL DEL PAQUETE (.ZIP DUAL ES & EN)"
        if is_es else
        "END-TO-END DECISION TRANSMISSION PIPELINE + VERIFIED PACKAGE STRUCTURE (.ZIP DUAL ES & EN)"
    )
    draw.text((bx + 20, by + 16), flow_title, font=f_card_b, fill=(56, 189, 248))

    nodes = [
        ("1. SUITE 01 · MBA", "PESTEL + Porter + DAFO + BCG + McKinsey" if is_es else "PESTEL + Porter + SWOT + BCG + McKinsey", (239, 68, 68)),
        ("2. SUITE 02 · DECISIONES" if is_es else "2. SUITE 02 · DECISIONS", "DAR Veto + RICE/ICE + DCF VAN/TIR" if is_es else "DAR Veto + RICE/ICE + DCF NPV/IRR", (245, 158, 11)),
        ("3. SUITE 03 · PMBOK", "RACI + AMFE + PERT + EVM + Stock ROP" if is_es else "RACI + FMEA + PERT + EVM + Safety Stock", (16, 185, 129)),
    ]
    nx = bx + 20
    ny = by + 46
    nw = 335
    nh = 64
    for i, (ntitle, nsub, ncol) in enumerate(nodes):
        draw.rounded_rectangle([nx, ny, nx + nw, ny + nh], radius=8, fill=(24, 34, 53), outline=ncol, width=2)
        draw.text((nx + 14, ny + 12), ntitle, font=f_card_b, fill=ncol)
        draw.text((nx + 14, ny + 34), nsub, font=f_card_r, fill=(226, 232, 240))
        if i < 2:
            ax1 = nx + nw + 6
            ax2 = nx + nw + 28
            ay = ny + nh // 2
            draw.line([(ax1, ay), (ax2, ay)], fill=(56, 189, 248), width=3)
            draw.polygon([(ax2 + 6, ay), (ax2 - 2, ay - 5), (ax2 - 2, ay + 5)], fill=(56, 189, 248))
        nx += nw + 40

    # Package tree bullets below flow
    tree_lines = (
        [
            "• 01_VERSION_ESPANOL/  ->  13 Modelos Excel (.xlsx + Sheets) · 13 Decks PowerPoint 16:9 Minto · 13 Guías PDF",
            "• 02_ENGLISH_VERSION/  ->  13 Excel Models (.xlsx + Sheets) · 13 PowerPoint 16:9 Minto Decks · 13 PDF Guides",
            "• Cero macros VBA vulnerables · Fórmulas dinámicas protegidas · Acceso vitalicio e inmediato en un solo .ZIP",
        ]
        if is_es else
        [
            "• 01_VERSION_ESPANOL/  ->  13 Excel Models (.xlsx + Sheets) · 13 PowerPoint 16:9 Minto Decks · 13 PDF Guides",
            "• 02_ENGLISH_VERSION/  ->  13 Excel Models (.xlsx + Sheets) · 13 PowerPoint 16:9 Minto Decks · 13 PDF Guides",
            "• Zero brittle VBA macros · Protected native dynamic array formulas · Lifetime immediate access in one .ZIP",
        ]
    )
    ty = by + 132
    for tline in tree_lines:
        draw.text((bx + 22, ty), tline, font=f_card_r, fill=(203, 213, 225))
        ty += 24

    # Right commercial CTA box inside bottom band
    cbx = bx + bw_box - 385
    cby = by + 22
    cbw = 363
    cbh = bh_box - 44
    draw.rounded_rectangle([cbx, cby, cbx + cbw, cby + cbh], radius=10, fill=(16, 38, 56), outline=(245, 158, 11), width=2)

    draw.text((cbx + 20, cby + 18), "MEGA BUNDLE TOTAL (13 PACKS)" if is_es else "TOTAL MEGA BUNDLE (13 PACKS)", font=f_card_b, fill=(245, 158, 11))
    draw.text((cbx + 20, cby + 44), f"{total_files} archivos ejecutivos ES + EN" if is_es else f"{total_files} bilingual ES + EN executive files", font=f_card_r, fill=(226, 232, 240))

    draw.text((cbx + 20, cby + 84), "39 €", font=f_price_big, fill=(52, 211, 153))
    draw.text((cbx + 98, cby + 93), "82 €" if is_es else "€82", font=f_card_b, fill=(148, 163, 184))
    draw.line([(cbx + 95, cby + 102), (cbx + 136, cby + 102)], fill=(239, 68, 68), width=2)

    save_badge = "AHORRO >52%" if is_es else "SAVE >52%"
    draw.rounded_rectangle([cbx + 150, cby + 88, cbx + 260, cby + 114], radius=5, fill=(245, 158, 11))
    draw.text((cbx + 162, cby + 93), save_badge, font=f_win_badge, fill=(15, 23, 42))

    draw.text((cbx + 20, cby + 138), "Descarga inmediata .ZIP · Factura B2B IVA/VIES" if is_es else "Instant .ZIP download · Deductible VAT/VIES", font=f_card_r, fill=(148, 163, 184))
    draw.text((cbx + 20, cby + 160), "Excel 2016–365 · Google Sheets · PowerPoint 16:9", font=f_card_r, fill=(148, 163, 184))

    # 4. FOOTER (y = 942)
    draw.text((40, 944), "DATALARIA.COM • EXECUTIVE DECISION ECOSYSTEM", font=f_footer_b, fill=(148, 163, 184))
    draw.text(
        (420, 944),
        "Pirámide de Minto · Estándares Tier-1 MBA, CMMI DAR, PMI PMBOK 7ª Ed. & APICS" if is_es else "Minto Pyramid · Tier-1 MBA, CMMI DAR, PMI PMBOK 7th Ed. & APICS Standards",
        font=f_footer,
        fill=(148, 163, 184),
    )

    out_paths = [
        (
            "content/es/posts/executive-decision-packs-framework-cuantitativo/preview-pack.png"
            if is_es else
            "content/en/posts/executive-decision-packs-quantitative-framework/preview-pack.png"
        ),
        f"static/images/recursos/mega-bundle-preview-{lang}.png",
    ]
    for p in out_paths:
        os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
        im.save(p, format="PNG", quality=95)
        print(f"Saved: {p} ({W}x{H})")


def main():
    generate_mega_bundle_preview("es")
    generate_mega_bundle_preview("en")


if __name__ == "__main__":
    main()
