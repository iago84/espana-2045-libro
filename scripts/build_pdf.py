#!/usr/bin/env python3
"""Build digital and print-ready ESPAÑA 2045 PDFs from the layout spec JSON."""

import json
import re
import sys
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, Table, TableStyle, HRFlowable, KeepTogether,
)

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / "ESPANA_2045_spec_maquetacion.json"
OUT_DIGITAL = ROOT / "ESPANA_2045_LIBRO_digital.pdf"
OUT_PRINT = ROOT / "ESPANA_2045_LIBRO_imprenta.pdf"

# --- Registro de fuentes del sistema Windows (embebidas en el PDF) ---
WIN_FONTS_DIR = Path(r"C:\Windows\Fonts")

# Registrar fuentes individuales
FONT_FILES = {
    "LiberationSerif": "times.ttf",
    "LiberationSerif-Bold": "timesbd.ttf",
    "LiberationSerif-Italic": "timesi.ttf",
    "LiberationSerif-BoldItalic": "timesbi.ttf",
    "LiberationSans": "arial.ttf",
    "LiberationSans-Bold": "arialbd.ttf",
    "LiberationSans-Italic": "ariali.ttf",
    "LiberationSans-BoldItalic": "arialbi.ttf",
    "LiberationSymbol": "symbol.ttf",
}

for reg_name, ttf_name in FONT_FILES.items():
    ttf_path = WIN_FONTS_DIR / ttf_name
    if ttf_path.exists():
        try:
            pdfmetrics.registerFont(TTFont(reg_name, str(ttf_path)))
        except Exception as e:
            print(f"Advertencia: no se pudo registrar fuente {reg_name}: {e}")

# Registrar familias de fuentes para que <b> y <i> funcionen en Paragraph
pdfmetrics.registerFontFamily(
    "LiberationSerif",
    normal="LiberationSerif",
    bold="LiberationSerif-Bold",
    italic="LiberationSerif-Italic",
    boldItalic="LiberationSerif-BoldItalic",
)
pdfmetrics.registerFontFamily(
    "LiberationSans",
    normal="LiberationSans",
    bold="LiberationSans-Bold",
    italic="LiberationSans-Italic",
    boldItalic="LiberationSans-BoldItalic",
)


def load_spec(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def md_to_paras(text, styles):
    """Convert basic markdown to reportlab flowables."""
    flowables = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("### "):
            flowables.append(Paragraph(stripped[4:], styles["h3"]))
            i += 1
            continue
        if stripped.startswith("## "):
            flowables.append(Paragraph(stripped[3:], styles["h2"]))
            i += 1
            continue
        if stripped.startswith("# "):
            flowables.append(Paragraph(stripped[2:], styles["h1"]))
            i += 1
            continue
        if stripped.startswith("#### "):
            flowables.append(Paragraph(stripped[5:], styles["h4"]))
            i += 1
            continue

        if re.match(r"^\s*\*\s+", stripped) or re.match(r"^\s*-\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*[\*\-\+]\s+", lines[i].strip()):
                item_text = re.sub(r"^\s*[\*\-\+]\s+", "", lines[i].strip())
                item_text = inline(item_text)
                items.append(Paragraph("&bull; " + item_text, styles["bullet"]))
                i += 1
            flowables.extend(items)
            continue

        if re.match(r"^\s*\d+\.\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i].strip()):
                item_text = re.sub(r"^\s*\d+\.\s+", "", lines[i].strip())
                item_text = inline(item_text)
                items.append(Paragraph(item_text, styles["numbered"]))
                i += 1
            flowables.extend(items)
            continue

        if stripped.startswith("|") or stripped.startswith("---"):
            table_rows = []
            while i < len(lines) and (lines[i].strip().startswith("|") or lines[i].strip().startswith("---")):
                raw = lines[i].strip()
                if raw.startswith("---"):
                    i += 1
                    continue
                if raw.startswith("|"):
                    cells = [c.strip() for c in raw.strip("|").split("|")]
                    # limpiar residuos de conversion markdown (; al inicio/final) y celdas vacias al final
                    cells = [re.sub(r"^;\s*|;\s*$", "", c).strip() for c in cells]
                    while cells and cells[-1] == "":
                        cells.pop()
                    if cells:
                        table_rows.append([Paragraph(inline(c), styles["cell"]) for c in cells])
                i += 1
            if table_rows:
                # normalizar numero de columnas
                max_cols = max(len(r) for r in table_rows)
                norm_rows = []
                for r in table_rows:
                    norm_rows.append(r + [Paragraph("", styles["cell"])] * (max_cols - len(r)))
                t = Table(norm_rows, repeatRows=1)
                t.setStyle(TableStyle([
                    ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#999999")),
                    ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eeeeee")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 4),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                    ("TOPPADDING", (0, 0), (-1, -1), 3),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ]))
                flowables.append(t)
                flowables.append(Spacer(1, 6))
            continue

        if stripped == "---":
            flowables.append(HRFlowable(width="100%", thickness=0.6, color=HexColor("#cccccc"), spaceBefore=4, spaceAfter=8))
            i += 1
            continue

        if stripped:
            para_text = inline(stripped)
            flowables.append(Paragraph(para_text, styles["body"]))
        i += 1

    return flowables


def inline(text):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*", r"<i>\1</i>", text)
    text = re.sub(r"\$\$(.+?)\$\$", r"<i>\1</i>", text, flags=re.DOTALL)
    text = re.sub(r"\$(.+?)\$", r"<i>\1</i>", text)
    return text


def build_styles(spec):
    tf = spec.get("tipografia", {})
    body_font = tf.get("cuerpo", "LiberationSerif")
    body_size = tf.get("cuerpo_pt", 10)
    title_font = tf.get("titulo", "LiberationSerif-Bold")
    title_size = tf.get("titulo_pt", 20)
    leading = body_size * tf.get("interlineado", 1.5)

    styles = {}
    styles["body"] = ParagraphStyle(
        "body", fontName=body_font, fontSize=body_size, leading=leading,
        alignment=TA_JUSTIFY, spaceAfter=6,
    )
    styles["h1"] = ParagraphStyle(
        "h1", fontName=title_font, fontSize=title_size + 4, leading=(title_size + 4) * 1.2,
        alignment=TA_LEFT, spaceBefore=14, spaceAfter=8, textColor=HexColor("#111111"),
    )
    styles["h2"] = ParagraphStyle(
        "h2", fontName=title_font, fontSize=title_size + 2, leading=(title_size + 2) * 1.2,
        alignment=TA_LEFT, spaceBefore=12, spaceAfter=6, textColor=HexColor("#222222"),
    )
    styles["h3"] = ParagraphStyle(
        "h3", fontName=body_font, fontSize=body_size + 2, leading=(body_size + 2) * 1.2,
        alignment=TA_LEFT, spaceBefore=10, spaceAfter=4, textColor=HexColor("#333333"),
    )
    styles["h4"] = ParagraphStyle(
        "h4", fontName=body_font, fontSize=body_size + 1, leading=(body_size + 1) * 1.2,
        alignment=TA_LEFT, spaceBefore=8, spaceAfter=3, textColor=HexColor("#333333"),
    )
    styles["bullet"] = ParagraphStyle(
        "bullet", parent=styles["body"], leftIndent=14, bulletIndent=4, spaceAfter=3,
    )
    styles["numbered"] = ParagraphStyle(
        "numbered", parent=styles["body"], leftIndent=14, bulletIndent=4, spaceAfter=3,
    )
    styles["cell"] = ParagraphStyle(
        "cell", fontName=body_font, fontSize=body_size - 1, leading=(body_size - 1) * 1.2,
        alignment=TA_LEFT, spaceAfter=0,
    )
    styles["part"] = ParagraphStyle(
        "part", fontName=title_font, fontSize=title_size + 6, leading=(title_size + 6) * 1.1,
        alignment=TA_CENTER, spaceBefore=2, spaceAfter=2, textColor=white,
    )
    styles["cover_title"] = ParagraphStyle(
        "cover_title", fontName=title_font, fontSize=title_size + 8, leading=(title_size + 8) * 1.1,
        alignment=TA_CENTER, textColor=HexColor("#111111"),
    )
    styles["cover_sub"] = ParagraphStyle(
        "cover_sub", fontName=body_font, fontSize=body_size + 2, leading=(body_size + 2) * 1.3,
        alignment=TA_CENTER, textColor=HexColor("#333333"),
    )
    styles["cover_meta"] = ParagraphStyle(
        "cover_meta", fontName=body_font, fontSize=body_size, leading=(body_size) * 1.4,
        alignment=TA_CENTER, textColor=HexColor("#555555"),
    )
    styles["dedicatoria"] = ParagraphStyle(
        "dedicatoria", fontName=body_font, fontSize=body_size + 1, leading=(body_size + 1) * 1.5,
        alignment=TA_CENTER, textColor=HexColor("#444444"),
    )
    return styles


def header_footer(canvas, doc, spec, print_mode, draft=True):
    canvas.saveState()
    w, h = doc.pagesize
    if doc.page > 1:
        canvas.setFont("LiberationSerif", 8)
        canvas.setFillColor(HexColor("#666666"))
        canvas.drawString(doc.leftMargin, h - 14, spec.get("titulo", "ESPAÑA 2045"))
        canvas.drawRightString(w - doc.rightMargin, h - 14, f"Página {doc.page}")
        canvas.setStrokeColor(HexColor("#cccccc"))
        canvas.setLineWidth(0.4)
        canvas.line(doc.leftMargin, h - 18, w - doc.rightMargin, h - 18)
        canvas.line(doc.leftMargin, 18, w - doc.rightMargin, 18)
        canvas.drawString(doc.leftMargin, 10, spec.get("autora", "") + "  |  " + spec.get("editorial", ""))
        if draft:
            canvas.drawRightString(w - doc.rightMargin, 10, "Borrador editorial — no validado para publicación")
        else:
            canvas.drawRightString(w - doc.rightMargin, 10, "Version candidata — revisar antes de imprenta")
    canvas.restoreState()


def make_doc(path, spec, print_mode, draft=True):
    fmt = spec.get("formato", {})
    width = fmt.get("ancho_mm", 152.4) * mm
    height = fmt.get("alto_mm", 228.6) * mm
    if print_mode:
        bleed = fmt.get("sangrado_mm", 3) * mm
        width += 2 * bleed
        height += 2 * bleed

    doc = BaseDocTemplate(
        str(path), pagesize=(width, height),
        leftMargin=fmt.get("margen_exterior_mm", 15) * mm,
        rightMargin=fmt.get("margen_exterior_mm", 15) * mm,
        topMargin=fmt.get("margen_sup_mm", 18) * mm,
        bottomMargin=fmt.get("margen_inf_mm", 20) * mm,
        title=spec.get("titulo", ""),
        author=spec.get("autora", ""),
        subject=spec.get("subtitulo", ""),
        creator="ESPAÑA 2045 build_pdf.py",
    )

    frame = Frame(
        doc.leftMargin, doc.bottomMargin,
        doc.width, doc.height, id="main",
        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
    )
    doc.addPageTemplates([
        PageTemplate(id="page", frames=[frame],
                     onPage=lambda c, d: header_footer(c, d, spec, print_mode, draft)),
    ])
    return doc


def build_story(spec, styles):
    story = []

    story.append(Spacer(1, 60))
    story.append(Paragraph(spec.get("titulo", ""), styles["cover_title"]))
    story.append(Spacer(1, 18))
    story.append(Paragraph(spec.get("subtitulo", ""), styles["cover_sub"]))
    story.append(Spacer(1, 40))
    story.append(HRFlowable(width="40%", thickness=0.8, color=HexColor("#999999")))
    story.append(Spacer(1, 30))
    story.append(Paragraph(f"Autoría: {spec.get('autora', '')}", styles["cover_meta"]))
    story.append(Paragraph(f"Editorial: {spec.get('editorial', '')}", styles["cover_meta"]))
    story.append(Paragraph(f"IBN: {spec.get('isbn', '<pendiente>')}", styles["cover_meta"]))
    story.append(Paragraph(f"Idioma: {spec.get('idioma_publicacion', 'es')}", styles["cover_meta"]))
    story.append(Spacer(1, 60))
    extras = spec.get("extras", {})
    if extras.get("dedicatoria"):
        story.append(Paragraph(f"<i>{extras['dedicatoria']}</i>", styles["dedicatoria"]))
    story.append(PageBreak())

    for part in spec.get("partes", []):
        part_table = Table([[Paragraph(part["titulo"], styles["part"])]], colWidths=[doc_width_for(spec)])
        part_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), HexColor("#1a1a1a")),
            ("TOPPADDING", (0, 0), (-1, -1), 14),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
        ]))
        story.append(KeepTogether([part_table, Spacer(1, 18)]))
        story.append(PageBreak())

        for poema in part.get("poemas", []):
            story.append(Paragraph(f"{poema['id']} — {poema['titulo']}", styles["h1"]))
            story.append(Spacer(1, 6))
            texto = poema.get("texto", "") or poema.get("texto_markdown", "")
            story.extend(md_to_paras(texto, styles))
            story.append(Spacer(1, 10))
            story.append(HRFlowable(width="100%", thickness=0.5, color=HexColor("#dddddd"), spaceBefore=2, spaceAfter=2))
            story.append(PageBreak())

    anexos_title = spec.get("partes", [])[-1]
    story.append(Paragraph("ANEXOS Y FUENTES", styles["h1"]))
    story.append(Spacer(1, 8))
    colofon = extras.get("colofon", "")
    if colofon:
        story.append(Spacer(1, 20))
        story.append(HRFlowable(width="60%", thickness=0.8, color=HexColor("#999999")))
        story.append(Spacer(1, 14))
        story.append(Paragraph(colofon, styles["dedicatoria"]))

    return story


def doc_width_for(spec):
    fmt = spec.get("formato", {})
    width = fmt.get("ancho_mm", 152.4) * mm
    return width


def main():
    import argparse
    spec = load_spec(SPEC_PATH)
    styles = build_styles(spec)

    parser = argparse.ArgumentParser(description="Build ESPAÑA 2045 PDFs")
    parser.add_argument("--draft", action="store_true", default=True, help="marcar como borrador (encabezado)")
    parser.add_argument("--final", action="store_true", help="marcar como version candidata (sin leyenda de borrador)")
    args = parser.parse_args()
    draft = args.draft and not args.final

    print("Building digital PDF...")
    doc = make_doc(OUT_DIGITAL, spec, print_mode=False, draft=draft)
    story = build_story(spec, styles)
    doc.build(story)
    print(f"Written: {OUT_DIGITAL.relative_to(ROOT)}")

    print("Building print-ready PDF...")
    doc = make_doc(OUT_PRINT, spec, print_mode=True, draft=draft)
    story = build_story(spec, styles)
    doc.build(story)
    print(f"Written: {OUT_PRINT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
