#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_preview.py
===================
Genera las imágenes de vista previa de alta resolución (1600x980 px) del
Mega Bundle Suite 03: Control Operativo & Métricas PMBOK en español e inglés:
- static/images/recursos/suite-03-preview-es.png
- static/images/recursos/suite-03-preview-en.png
- content/es/posts/control-operativo-pmbok-framework-cuantitativo/preview-pack.png
- content/en/posts/operational-control-pmbok-quantitative-framework/preview-pack.png

Integra capturas reales de alta resolución de los 5 Executive Decision Packs
individuales (Matriz RACI, AMFE/FMEA, PERT 3 Puntos, EVM Curva S y Stock ROP)
en el estándar visual Dark-Slate Tier-1 (1600x980 px) sin emojis Unicode rotos.
"""

import os
from PIL import Image, ImageDraw, ImageFont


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


def draw_window_header(draw, x, y, w, h, title, bg_color, font, price_badge=None, f_badge=None):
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
    if price_badge and f_badge:
        pb_box = f_badge.getbbox(price_badge)
        pw = pb_box[2] - pb_box[0] + 14
        draw.rounded_rectangle([x + w - pw - 8, y + 5, x + w - 8, y + h - 5], radius=4, fill=(15, 23, 42))
        draw.text((x + w - pw - 1, y + 7), price_badge, font=f_badge, fill=(52, 211, 153))


def generate_preview_suite03(lang="es"):
    is_es = (lang == "es")
    W, H = 1600, 980
    im = Image.new("RGB", (W, H), (11, 17, 32))
    draw = ImageDraw.Draw(im)

    draw.rounded_rectangle([15, 15, W - 15, H - 15], radius=16, outline=(30, 41, 59), width=2)

    f_badge = get_font(12, bold=True)
    f_title = get_font(25, bold=True)
    f_subtitle = get_font(12.5, bold=False)
    f_pill = get_font(11.5, bold=True)
    f_win_title = get_font(11.5, bold=True)
    f_win_badge = get_font(10, bold=True)
    f_card_b = get_font(11.5, bold=True)
    f_card_r = get_font(10.5, bold=False)
    f_price_big = get_font(24, bold=True)
    f_footer = get_font(11, bold=False)
    f_footer_b = get_font(11, bold=True)
    f_kpi_sub = get_font(9.5, bold=False)

    # 1. HEADER (y = 25 .. 105)
    badge_text = (
        "SUITE 03 MEGA BUNDLE • ARSENAL DE CONTROL OPERATIVO & PMBOK (5 PACKS)"
        if is_es else
        "SUITE 03 MEGA BUNDLE • COMPLETE OPERATIONAL CONTROL & PMBOK ARSENAL (5 PACKS)"
    )
    b_box = f_badge.getbbox(badge_text)
    bw = (b_box[2] - b_box[0]) + 24
    draw.rounded_rectangle([40, 26, 40 + bw, 48], radius=6, fill=(15, 36, 58), outline=(37, 99, 235), width=1)
    draw.text((52, 30), badge_text, font=f_badge, fill=(56, 189, 248))

    title_text = (
        "SUITE 03: CONTROL OPERATIVO & MÉTRICAS PMBOK (5 EN 1)"
        if is_es else
        "SUITE 03: OPERATIONAL CONTROL & PMBOK METRICS (5-IN-1)"
    )
    draw.text((40, 52), title_text, font=f_title, fill=(248, 250, 252))

    sub_text = (
        "MATRIZ RACI  •  MATRIZ AMFE / FMEA  •  PERT 3 PUNTOS  •  CUADRO DE MANDO EVM  •  STOCK SEGURIDAD & ROP"
        if is_es else
        "RACI WORKLOAD MATRIX  •  FMEA RISK MATRIX  •  3-POINT PERT  •  EVM DASHBOARD  •  SAFETY STOCK & ROP"
    )
    draw.text((42, 85), sub_text, font=f_subtitle, fill=(148, 163, 184))

    pills = [
        ("10 Excel .xlsx + Sheets", (16, 124, 65), (16, 185, 129)),
        ("10 PowerPoint 16:9 C-Level", (194, 65, 12), (245, 158, 11)),
        ("5 Guías Metodológicas PDF" if is_es else "5 PDF Methodology Guides", (30, 58, 138), (59, 130, 246)),
    ]
    px = W - 40
    for label, bg, border in reversed(pills):
        bbox = f_pill.getbbox(label)
        pw = bbox[2] - bbox[0] + 24
        draw.rounded_rectangle([px - pw, 50, px, 78], radius=6, fill=bg, outline=border, width=1)
        draw.text((px - pw + 12, 56), label, font=f_pill, fill=(255, 255, 255))
        px -= (pw + 12)

    # 2. 3x2 MOSAIC OF REAL CAPTURES FROM THE 5 SUITE 03 PACKS + ARCHITECTURE SUMMARY
    tools_meta = [
        {
            "path": (
                "content/es/posts/matriz-raci-balance-carga/preview-pack.png"
                if is_es else
                "content/en/posts/quantitative-raci-workload-matrix/preview-pack.png"
            ),
            "title": (
                "01 · Matriz RACI & Balance Carga (Excel + PPTX)"
                if is_es else
                "01 · RACI Workload Matrix (Excel + PPTX)"
            ),
            "badge": "Incluido (Val. 6€)" if is_es else "Included (Val. 6€)",
            "header_col": (16, 124, 65),
        },
        {
            "path": (
                "content/es/posts/matriz-riesgos-amfe-fmea/preview-pack.png"
                if is_es else
                "content/en/posts/quantitative-risk-matrix-fmea/preview-pack.png"
            ),
            "title": (
                "02 · Matriz Riesgos AMFE / FMEA (Excel + PPTX)"
                if is_es else
                "02 · Quantitative Risk FMEA (Excel + PPTX)"
            ),
            "badge": "Incluido (Val. 7€)" if is_es else "Included (Val. 7€)",
            "header_col": (190, 18, 60),
        },
        {
            "path": (
                "content/es/posts/estimacion-pert-3-puntos/preview-pack.png"
                if is_es else
                "content/en/posts/stochastic-3-point-pert-estimation/preview-pack.png"
            ),
            "title": (
                "03 · Estimación PERT 3 Puntos (Excel + PPTX)"
                if is_es else
                "03 · 3-Point PERT Estimation (Excel + PPTX)"
            ),
            "badge": "Incluido (Val. 6€)" if is_es else "Included (Val. 6€)",
            "header_col": (30, 58, 138),
        },
        {
            "path": (
                "content/es/posts/cuadro-mando-evm-valor-ganado/preview-pack.png"
                if is_es else
                "content/en/posts/earned-value-management-evm-dashboard/preview-pack.png"
            ),
            "title": (
                "04 · Cuadro EVM Valor Ganado (Excel + PPTX)"
                if is_es else
                "04 · EVM Earned Value S-Curve (Excel + PPTX)"
            ),
            "badge": "Incluido (Val. 8€)" if is_es else "Included (Val. 8€)",
            "header_col": (194, 65, 12),
        },
        {
            "path": (
                "content/es/posts/calculadora-stock-seguridad-rop/preview-pack.png"
                if is_es else
                "content/en/posts/safety-stock-reorder-point-calculator/preview-pack.png"
            ),
            "title": (
                "05 · Stock Seguridad & ROP (Excel + PPTX)"
                if is_es else
                "05 · Safety Stock & ROP (Excel + PPTX)"
            ),
            "badge": "Incluido (Val. 7€)" if is_es else "Included (Val. 7€)",
            "header_col": (109, 40, 217),
        },
    ]

    grid_x0 = 40
    grid_y0 = 115
    col_gap = 22
    row_gap = 20
    cell_w = (W - 80 - 2 * col_gap) // 3  # 492 px
    cell_h = (770 - row_gap) // 2         # 375 px
    header_h = 30

    for idx, tinfo in enumerate(tools_meta):
        r = idx // 3
        c = idx % 3
        cx = grid_x0 + c * (cell_w + col_gap)
        cy = grid_y0 + r * (cell_h + row_gap)

        draw.rounded_rectangle(
            [cx, cy, cx + cell_w, cy + cell_h],
            radius=8,
            fill=(15, 23, 42),
            outline=(51, 65, 85),
            width=2,
        )
        draw_window_header(
            draw,
            cx,
            cy,
            cell_w,
            header_h,
            tinfo["title"],
            tinfo["header_col"],
            f_win_title,
            price_badge=tinfo["badge"],
            f_badge=f_win_badge,
        )

        if not os.path.exists(tinfo["path"]):
            raise FileNotFoundError(f"Missing preview source image: {tinfo['path']}")

        src_img = Image.open(tinfo["path"]).convert("RGB")
        cropped = src_img.crop((35, 112, 1565, 885))
        target_w = cell_w - 8
        target_h = cell_h - header_h - 6
        resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
        im.paste(resized, (cx + 4, cy + header_h + 2))

        draw.rounded_rectangle(
            [cx, cy, cx + cell_w, cy + cell_h],
            radius=8,
            outline=(71, 85, 105),
            width=2,
        )

    # 3. 6th PANEL (BOTTOM RIGHT): SUITE 03 ARCHITECTURE & BUNDLE VALUE SUMMARY
    c6_x = grid_x0 + 2 * (cell_w + col_gap)
    c6_y = grid_y0 + 1 * (cell_h + row_gap)

    draw.rounded_rectangle(
        [c6_x, c6_y, c6_x + cell_w, c6_y + cell_h],
        radius=8,
        fill=(15, 23, 42),
        outline=(56, 189, 248),
        width=2,
    )
    suite_win_title = (
        "Suite 03 · El Motor Integrado de Control PMO"
        if is_es else
        "Suite 03 · The Integrated PMO Control Engine"
    )
    draw_window_header(
        draw,
        c6_x,
        c6_y,
        cell_w,
        header_h,
        suite_win_title,
        (30, 58, 138),
        f_win_title,
        price_badge="AHORRO 35%" if is_es else "SAVE 35%",
        f_badge=f_win_badge,
    )

    iy = c6_y + header_h + 10
    ix = c6_x + 14
    iw = cell_w - 28

    draw.text(
        (ix, iy),
        " CADENA SISTÉMICA DE EJECUCIÓN OPERATIVA:" if is_es else " SYSTEMIC OPERATIONAL EXECUTION PIPELINE:",
        font=f_win_badge,
        fill=(56, 189, 248),
    )
    iy += 18

    steps = [
        ("1. RACI", "Gobernanza A=1 & Balance FTEs (W_k)" if is_es else "Accountable A=1 & FTE Load Balance", (16, 185, 129)),
        ("2. AMFE", "Severidad x Ocurrencia x Detección = NPR" if is_es else "Severity x Occurrence x Detection = RPN", (244, 63, 94)),
        ("3. PERT", "Media Beta (o+4m+p)/6 & Buffers Z-Score" if is_es else "Beta Mean (o+4m+p)/6 & Z-Score Buffers", (59, 130, 246)),
        ("4. EVM", "Curva S, CPI, SPI & Proyección EAC" if is_es else "S-Curve, CPI, SPI & EAC Cost Forecast", (245, 158, 11)),
        ("5. ROP", "Stock Seguridad Estocástico & Lote EOQ" if is_es else "Stochastic Safety Buffer & EOQ Sizing", (168, 85, 247)),
    ]

    for s_tag, s_desc, s_col in steps:
        draw.rounded_rectangle([ix, iy, ix + iw, iy + 34], radius=5, fill=(24, 34, 53), outline=(51, 65, 85), width=1)
        draw.rounded_rectangle([ix + 4, iy + 5, ix + 96, iy + 29], radius=4, fill=(15, 23, 42), outline=s_col, width=1)
        draw.text((ix + 12, iy + 9), s_tag, font=f_win_badge, fill=s_col)
        draw.text((ix + 106, iy + 9), s_desc, font=f_card_r, fill=(226, 232, 240))
        iy += 38

    iy += 4
    draw.rounded_rectangle(
        [ix, iy, ix + iw, c6_y + cell_h - 12],
        radius=8,
        fill=(16, 38, 56),
        outline=(16, 185, 129),
        width=2,
    )
    offer_title = (
        "MEGA BUNDLE SUITE 03 (25 ARCHIVOS)"
        if is_es else
        "SUITE 03 MEGA BUNDLE (25 FILES)"
    )
    draw.text((ix + 14, iy + 10), offer_title, font=f_card_b, fill=(52, 211, 153))
    offer_sub = (
        "• 10 Modelos Excel/Sheets (ES+EN) auditables\n• 10 Decks PPTX 16:9 + 5 Guías PDF PMBOK"
        if is_es else
        "• 10 Auditable Excel/Sheets Models (ES+EN)\n• 10 Widescreen PPTX 16:9 + 5 PMBOK PDF Guides"
    )
    draw.text((ix + 14, iy + 30), offer_sub, font=f_card_r, fill=(203, 213, 225))

    draw.rounded_rectangle(
        [ix + iw - 124, iy + 12, ix + iw - 12, c6_y + cell_h - 22],
        radius=6,
        fill=(15, 23, 42),
        outline=(245, 158, 11),
        width=1,
    )
    draw.text((ix + iw - 110, iy + 15), "22 €", font=f_price_big, fill=(245, 158, 11))
    draw.text((ix + iw - 54, iy + 23), "34€", font=f_card_b, fill=(148, 163, 184))
    draw.line([ix + iw - 56, iy + 31, ix + iw - 24, iy + 31], fill=(239, 68, 68), width=2)
    draw.text(
        (ix + iw - 110, iy + 48),
        "Ahorro 35% (.ZIP)" if is_es else "Save 35% (.ZIP)",
        font=f_kpi_sub,
        fill=(52, 211, 153),
    )

    # 4. FOOTER (y = 900 .. 965)
    draw.text((45, 915), "DATALARIA.COM • EXECUTIVE OPERATIONS ENGINE", font=f_footer_b, fill=(100, 116, 139))
    draw.text(
        (45, 935),
        "Estándares PMI PMBOK / ISO 31000 / ANSI-EIA-748 / APICS" if is_es else "PMI PMBOK / ISO 31000 / ANSI-EIA-748 / APICS Standards",
        font=f_kpi_sub,
        fill=(71, 85, 105),
    )

    center_text = (
        "Fórmulas 100% Auditables • Celdas Desbloqueadas • Compatibilidad MS Excel & Google Sheets"
        if is_es else
        "100% Auditable Formulas • Unlocked Input Cells • MS Excel & Google Sheets Compatibility"
    )
    draw.text((440, 925), center_text, font=f_footer, fill=(203, 213, 225))

    dl_badge = "Descarga Inmediata (.ZIP)" if is_es else "Instant Download (.ZIP)"
    draw.rounded_rectangle([W - 240, 915, W - 40, 947], radius=6, fill=(15, 36, 58), outline=(56, 189, 248), width=1)
    draw.text((W - 222, 923), dl_badge, font=f_footer_b, fill=(56, 189, 248))

    return im


def main():
    os.makedirs("static/images/recursos", exist_ok=True)
    os.makedirs("content/es/posts/control-operativo-pmbok-framework-cuantitativo", exist_ok=True)
    os.makedirs("content/en/posts/operational-control-pmbok-quantitative-framework", exist_ok=True)

    im_es = generate_preview_suite03(lang="es")
    p_static_es = "static/images/recursos/suite-03-preview-es.png"
    p_post_es = "content/es/posts/control-operativo-pmbok-framework-cuantitativo/preview-pack.png"
    im_es.save(p_static_es, "PNG", optimize=True)
    im_es.save(p_post_es, "PNG", optimize=True)
    print(f"[OK] Generated {p_static_es} and {p_post_es} ({im_es.size})")

    im_en = generate_preview_suite03(lang="en")
    p_static_en = "static/images/recursos/suite-03-preview-en.png"
    p_post_en = "content/en/posts/operational-control-pmbok-quantitative-framework/preview-pack.png"
    im_en.save(p_static_en, "PNG", optimize=True)
    im_en.save(p_post_en, "PNG", optimize=True)
    print(f"[OK] Generated {p_static_en} and {p_post_en} ({im_en.size})")


if __name__ == "__main__":
    main()
