"""Build client-ready Word and PDF copies of the Nutrisign proposal pack."""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Mm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"D:\Projects\Nutrisign\docs")
OUT = ROOT / "client-pack"
DIAG = OUT / "_diagrams"

GREEN = RGBColor(0x1B, 0x4D, 0x3E)
GREEN_MID = RGBColor(0x24, 0x5C, 0x4A)
INK = RGBColor(0x1F, 0x29, 0x33)
SLATE = RGBColor(0x5C, 0x6B, 0x73)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RULE = "D5DDD8"
HEADER_FILL = "1B4D3E"
ALT_FILL = "F4F7F5"

PAGE_W = Mm(210)
PAGE_H = Mm(297)
MARGIN_X = Mm(16)
CONTENT_W = 178  # mm, page width minus both side margins

FONT = r"C:\Windows\Fonts\calibri.ttf"
FONT_B = r"C:\Windows\Fonts\calibrib.ttf"
TOKEN = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\))")


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_B if bold else FONT, size)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = word if not current else f"{current} {word}"
        if draw.textlength(trial, font=font) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


def draw_centered(draw, box, lines, font, fill):
    x0, y0, x1, y1 = box
    heights = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        heights.append(bbox[3] - bbox[1])
    gap = 8
    total = sum(heights) + gap * (max(len(lines) - 1, 0))
    y = y0 + max(0, (y1 - y0 - total) / 2)
    for line, height in zip(lines, heights):
        width = draw.textlength(line, font=font)
        draw.text((x0 + (x1 - x0 - width) / 2, y), line, font=font, fill=fill)
        y += height + gap


def rounded(draw, box, fill, outline, radius=18, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow_down(draw, x, y0, y1, color):
    if y1 - y0 < 16:
        return
    draw.line((x, y0, x, y1 - 12), fill=color, width=4)
    draw.polygon([(x - 9, y1 - 14), (x + 9, y1 - 14), (x, y1)], fill=color)


def make_diagrams() -> dict[str, Path]:
    DIAG.mkdir(parents=True, exist_ok=True)
    paths = {
        "phases": DIAG / "phases.png",
        "architecture": DIAG / "architecture.png",
        "recommendation": DIAG / "recommendation.png",
    }
    draw_phases(paths["phases"])
    draw_architecture(paths["architecture"])
    draw_recommendation(paths["recommendation"])
    return paths


def draw_phases(path: Path) -> None:
    w, h = 2000, 460
    img = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(img)
    title_font = load_font(40, True)
    sub_font = load_font(28, False)
    labels = [
        ("Phase 0", "Discovery and prototype"),
        ("Phase 1", "MVP release"),
        ("Phase 2", "Brand portal and review"),
        ("Phase 3", "Markets and commerce"),
    ]
    box_w, box_h, gap = 400, 200, 70
    total = len(labels) * box_w + (len(labels) - 1) * gap
    x = (w - total) // 2
    y = 130
    green = (0x1B, 0x4D, 0x3E)
    soft = (0xE7, 0xF0, 0xEC)
    ink = (0x1F, 0x29, 0x33)
    for index, (title, subtitle) in enumerate(labels):
        fill = green if index == 1 else soft
        title_color = (255, 255, 255) if index == 1 else green
        sub_color = (0xD7, 0xE6, 0xDF) if index == 1 else ink
        rounded(draw, (x, y, x + box_w, y + box_h), fill, green, radius=24, width=4)
        draw_centered(draw, (x + 20, y + 28, x + box_w - 20, y + 110), [title], title_font, title_color)
        draw_centered(
            draw,
            (x + 24, y + 110, x + box_w - 24, y + 185),
            wrap_text(draw, subtitle, sub_font, box_w - 56),
            sub_font,
            sub_color,
        )
        if index < len(labels) - 1:
            ax = x + box_w + 8
            ay = y + box_h // 2
            draw.line((ax, ay, ax + gap - 24, ay), fill=green, width=4)
            draw.polygon([(ax + gap - 26, ay - 10), (ax + gap - 26, ay + 10), (ax + gap - 8, ay)], fill=green)
        x += box_w + gap
    img.save(path, "PNG")


def band_boxes(draw, y, height, items, fill, outline, text_fill, font):
    left, right, gap = 300, 1940, 22
    box_w = (right - left - gap * (len(items) - 1)) // len(items)
    x = left
    for item in items:
        rounded(draw, (x, y, x + box_w, y + height), fill, outline, radius=16, width=3)
        lines = wrap_text(draw, item, font, box_w - 40)
        draw_centered(draw, (x + 16, y + 12, x + box_w - 16, y + height - 12), lines, font, text_fill)
        x += box_w + gap


def draw_architecture(path: Path) -> None:
    w, h = 2000, 1180
    img = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(img)
    label_font = load_font(30, True)
    box_font = load_font(30, True)
    note_font = load_font(26, False)
    green = (0x1B, 0x4D, 0x3E)
    soft = (0xE7, 0xF0, 0xEC)
    cream = (0xF7, 0xF1, 0xE8)
    gold = (0x8C, 0x6A, 0x3D)
    slate_bg = (0xEE, 0xF2, 0xF5)
    slate = (0x3E, 0x4C, 0x54)
    ink = (0x1F, 0x29, 0x33)
    white = (255, 255, 255)
    bands = [
        (50, "Clients", ["React Native apps, Android and iOS", "Consumer website", "Admin and brand portal"], soft, green, ink),
        (310, "Platform", ["TLS and firewall", "NestJS API, one modular service", "Versioned rules and background jobs"], green, green, white),
        (570, "Data", ["PostgreSQL", "Private file storage", "Redis", "Append-only audit"], cream, gold, ink),
        (830, "External", ["SMS and email OTP", "Analytics, no health data", "Authorised seller websites"], slate_bg, slate, ink),
    ]
    for y, label, items, fill, outline, text in bands:
        draw.text((36, y + 48), label.upper(), font=label_font, fill=green)
        band_boxes(draw, y, 150, items, fill, outline, text, box_font)
        if y < 830:
            arrow_down(draw, 1120, y + 158, y + 300, green)
    note = "The server decides eligibility. The apps display the result. A seller website opens only after a tracked redirect."
    draw_centered(draw, (80, 1040, 1920, 1140), wrap_text(draw, note, note_font, 1760), note_font, slate)
    img.save(path, "PNG")


def draw_recommendation(path: Path) -> None:
    w, h = 2000, 780
    img = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(img)
    font = load_font(30, True)
    small = load_font(26, False)
    green = (0x1B, 0x4D, 0x3E)
    soft = (0xE7, 0xF0, 0xEC)
    cream = (0xF7, 0xF1, 0xE8)
    gold = (0x8C, 0x6A, 0x3D)
    ink = (0x1F, 0x29, 0x33)
    white = (255, 255, 255)
    rows = [
        ["Input snapshot", "Data sufficiency", "Hard safety gate", "Market gate"],
        ["Need-state match", "Suitability rank", "Reasons and cautions", "Compare, seller link, or lead"],
    ]
    box_w, box_h, gap_x = 420, 140, 36
    total = 4 * box_w + 3 * gap_x
    origin_x = (w - total) // 2
    tops = [40, 300]
    for r, row in enumerate(rows):
        y = tops[r]
        for c, label in enumerate(row):
            x = origin_x + c * (box_w + gap_x)
            fill, text = ((green, white) if label == "Hard safety gate" else (soft, ink))
            rounded(draw, (x, y, x + box_w, y + box_h), fill, green, radius=18, width=3)
            draw_centered(
                draw,
                (x + 18, y + 14, x + box_w - 18, y + box_h - 14),
                wrap_text(draw, label, font, box_w - 48),
                font,
                text,
            )
            if c < 3:
                ax = x + box_w + 4
                ay = y + box_h // 2
                draw.line((ax, ay, ax + gap_x - 18, ay), fill=green, width=4)
                draw.polygon(
                    [(ax + gap_x - 20, ay - 8), (ax + gap_x - 20, ay + 8), (ax + gap_x - 6, ay)],
                    fill=green,
                )
    # Route the end of row 1 into the start of row 2 through the gap.
    last_right = origin_x + 4 * box_w + 3 * gap_x
    first_mid_x = origin_x + box_w // 2
    y_leave = tops[0] + box_h
    y_join = tops[1]
    rail = last_right + 28
    mid = (y_leave + y_join) // 2
    draw.line((last_right, tops[0] + box_h // 2, rail, tops[0] + box_h // 2), fill=green, width=4)
    draw.line((rail, tops[0] + box_h // 2, rail, mid), fill=green, width=4)
    draw.line((rail, mid, first_mid_x, mid), fill=green, width=4)
    arrow_down(draw, first_mid_x, mid, y_join - 2, green)
    note_box = (origin_x, 520, origin_x + total, 640)
    rounded(draw, note_box, cream, gold, radius=16, width=3)
    note = "If a required input is missing, the flow stops at data sufficiency and asks for that input, or it shows insufficient information. Commercial terms never enter the rank."
    draw_centered(draw, (note_box[0] + 28, note_box[1] + 16, note_box[2] - 28, note_box[3] - 16), wrap_text(draw, note, small, total - 70), small, ink)
    img.save(path, "PNG")


def set_run_font(run, name, size, color, bold=False, italic=False):
    run.bold = bold
    run.italic = italic
    run.font.name = name
    run.font.size = Pt(size)
    run.font.color.rgb = color
    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), name)


def add_text(paragraph, text, size=11, color=INK, bold=False, italic=False):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) >= 4:
            run = paragraph.add_run(part[2:-2])
            set_run_font(run, "Calibri", size, color, True, italic)
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, "Consolas", max(size - 1, 9), GREEN_MID, False, italic)
        elif part.startswith("[") and "](" in part:
            match = re.match(r"\[([^\]]+)\]\(([^)]+)\)", part)
            label = match.group(1) if match else part
            label = label.replace("_", " ").replace(".md", "")
            run = paragraph.add_run(label)
            set_run_font(run, "Calibri", size, GREEN, True, italic)
        else:
            run = paragraph.add_run(part)
            set_run_font(run, "Calibri", size, color, bold, italic)


def shade_cell(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, margin=50):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for edge in ("top", "left", "bottom", "right"):
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:w"), str(margin))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def set_table_borders(table, color=RULE):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)
        borders.append(element)
    existing = tbl_pr.find(qn("w:tblBorders"))
    if existing is not None:
        tbl_pr.remove(existing)
    tbl_pr.append(borders)


def set_table_width(table, width_mm: int):
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:type"), "dxa")
    tbl_w.set(qn("w:w"), str(int(width_mm * 56.7)))
    layout = tbl_pr.find(qn("w:tblLayout"))
    if layout is None:
        layout = OxmlElement("w:tblLayout")
        tbl_pr.append(layout)
    layout.set(qn("w:type"), "fixed")


def mark_header_row(row):
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:tblHeader"))


def column_widths(rows: list[list[str]]) -> list[int]:
    cols = len(rows[0])
    weights = []
    for index in range(cols):
        longest = max(len(row[index]) for row in rows)
        header = rows[0][index]
        if re.fullmatch(r"[A-Za-z]{1,4}", header) or header in {"ID", "WP"}:
            weights.append(8)
        elif longest <= 16:
            weights.append(12)
        else:
            weights.append(min(max(longest, 18), 90))
    total = sum(weights) or 1
    widths = [max(18, int(CONTENT_W * weight / total)) for weight in weights]
    widths[-1] += CONTENT_W - sum(widths)
    return widths


def add_bottom_border(paragraph, color="1B4D3E", size="12"):
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_field(paragraph, instruction: str):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(separate)
    placeholder = paragraph.add_run(" ")
    end_run = paragraph.add_run()
    end_run._r.append(end)
    for item in (run, placeholder, end_run):
        set_run_font(item, "Calibri", 9, SLATE)


def configure_styles(doc: Document):
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.08
    for style_name, size, before, after, color in (
        ("Heading 1", 16, 16, 6, GREEN),
        ("Heading 2", 13, 12, 4, GREEN_MID),
        ("Heading 3", 12, 10, 3, GREEN_MID),
    ):
        style = doc.styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.italic = False
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True


def configure_section(section, footer_left: str):
    section.page_width = PAGE_W
    section.page_height = PAGE_H
    section.left_margin = MARGIN_X
    section.right_margin = MARGIN_X
    section.top_margin = Mm(18)
    section.bottom_margin = Mm(16)
    section.header_distance = Cm(0.6)
    section.footer_distance = Cm(0.5)

    header = section.header.paragraphs[0]
    header.paragraph_format.space_after = Pt(2)
    add_text(header, "Nutrisign", size=9, color=GREEN, bold=True)
    add_text(header, "   ·   Longevity and personalised nutrition marketplace   ·   Client confidential", size=9, color=SLATE)
    add_bottom_border(header)

    footer = section.footer.paragraphs[0]
    footer.paragraph_format.space_before = Pt(2)
    add_text(footer, footer_left, size=9, color=SLATE)
    add_field(footer, " PAGE ")
    add_text(footer, " of ", size=9, color=SLATE)
    add_field(footer, " NUMPAGES ")


def add_heading_styled(doc, text, level):
    sizes = {1: 16, 2: 13, 3: 12}
    paragraph = doc.add_heading(text, level=level)
    for run in paragraph.runs:
        set_run_font(run, "Calibri", sizes[level], GREEN if level == 1 else GREEN_MID, True)
    return paragraph


def add_body(doc, text, size=11, italic=False):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(8)
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.08
    add_text(paragraph, text, size=size, italic=italic)
    return paragraph


def add_list_item(doc, text, numbered):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.left_indent = Cm(0.75)
    paragraph.paragraph_format.first_line_indent = Cm(-0.45)
    paragraph.paragraph_format.space_after = Pt(3)
    paragraph.paragraph_format.space_before = Pt(0)
    prefix = paragraph.add_run(f"{numbered}   " if numbered else "•   ")
    set_run_font(prefix, "Calibri", 11, GREEN, True)
    add_text(paragraph, text, size=11)


def add_table(doc, rows):
    widths = column_widths(rows)
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_width(table, CONTENT_W)
    set_table_borders(table)
    for r_index, row_data in enumerate(rows):
        row = table.rows[r_index]
        if r_index == 0:
            mark_header_row(row)
        for c_index, value in enumerate(row_data):
            cell = row.cells[c_index]
            cell.width = Mm(widths[c_index])
            cell.text = ""
            set_cell_margins(cell)
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(0)
            paragraph.paragraph_format.space_before = Pt(0)
            if r_index == 0:
                shade_cell(cell, HEADER_FILL)
                add_text(paragraph, value, size=9, color=WHITE, bold=True)
            else:
                if r_index % 2 == 0:
                    shade_cell(cell, ALT_FILL)
                add_text(paragraph, value, size=9)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(2)
    spacer.paragraph_format.space_after = Pt(4)


def add_picture(doc, image: Path, caption: str):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(4)
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.add_run().add_picture(str(image), width=Mm(CONTENT_W - 2))
    caption_p = doc.add_paragraph()
    caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_p.paragraph_format.space_before = Pt(0)
    caption_p.paragraph_format.space_after = Pt(10)
    add_text(caption_p, caption, size=9, color=SLATE, italic=True)


def add_toc(doc):
    add_heading_styled(doc, "Contents", 1)
    paragraph = doc.add_paragraph()
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = r' TOC \o "1-2" \h \z \u '
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(separate)
    run._r.append(end)
    doc.add_page_break()


def add_cover(doc, meta_lines):
    banner = doc.add_table(rows=1, cols=1)
    set_table_width(banner, CONTENT_W)
    set_table_borders(banner, "1B4D3E")
    cell = banner.cell(0, 0)
    shade_cell(cell, HEADER_FILL)
    cell.text = ""
    set_cell_margins(cell, 140)
    first = cell.paragraphs[0]
    first.paragraph_format.space_before = Pt(4)
    first.paragraph_format.space_after = Pt(0)
    add_text(first, "NUTRISIGN", size=13, color=WHITE, bold=True)
    second = cell.add_paragraph()
    second.paragraph_format.space_before = Pt(2)
    second.paragraph_format.space_after = Pt(4)
    add_text(second, "LONGEVITY AND PERSONALISED NUTRITION MARKETPLACE", size=10, color=RGBColor(0xD7, 0xE6, 0xDF))

    title = doc.add_paragraph()
    title.paragraph_format.space_before = Pt(28)
    title.paragraph_format.space_after = Pt(0)
    add_text(title, "Software Requirements Specification", size=26, color=GREEN, bold=True)
    subtitle = doc.add_paragraph()
    subtitle.paragraph_format.space_before = Pt(0)
    subtitle.paragraph_format.space_after = Pt(8)
    add_text(subtitle, "and Technical Proposal", size=26, color=GREEN, bold=True)
    add_bottom_border(subtitle, "C4A46B", "16")

    intro = doc.add_paragraph()
    intro.paragraph_format.space_before = Pt(14)
    intro.paragraph_format.space_after = Pt(12)
    add_text(intro, "Response to the functional requirements and product database specification, version 1.0, 6 December 2026.", size=12)

    for line in meta_lines:
        meta = doc.add_paragraph()
        meta.paragraph_format.space_after = Pt(2)
        meta.paragraph_format.space_before = Pt(0)
        add_text(meta, line, size=12)

    note = doc.add_paragraph()
    note.paragraph_format.space_before = Pt(18)
    add_text(note, "Draft for review. This document sets scope, architecture, and the decisions needed before build. It does not set a fee.", size=11, color=SLATE, italic=True)
    doc.add_page_break()


def parse_blocks(text: str) -> list[dict]:
    lines = text.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped == "":
            i += 1
            continue
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            i += 1
            body = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            blocks.append({"type": "code", "lang": lang, "text": "\n".join(body)})
            i += 1
            continue
        if stripped.startswith("|"):
            raw_rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                raw_rows.append(lines[i].strip())
                i += 1
            parsed = []
            for raw in raw_rows:
                cells = [cell.strip() for cell in raw.strip("|").split("|")]
                if cells and all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells):
                    continue
                parsed.append(cells)
            if parsed:
                width = max(len(row) for row in parsed)
                blocks.append({"type": "table", "rows": [row + [""] * (width - len(row)) for row in parsed]})
            continue
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            blocks.append({"type": "heading", "level": min(level, 3), "text": stripped[level:].strip()})
            i += 1
            continue
        if stripped == "---":
            blocks.append({"type": "hr"})
            i += 1
            continue
        if re.match(r"^[-*] ", stripped):
            items = []
            while i < len(lines) and re.match(r"^[-*] ", lines[i].strip()):
                items.append(re.sub(r"^[-*] ", "", lines[i].strip()))
                i += 1
            blocks.append({"type": "ul", "items": items})
            continue
        if re.match(r"^\d+\. ", stripped):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i].strip()):
                number, item = re.match(r"^(\d+)\. (.*)$", lines[i].strip()).groups()
                items.append((number, item))
                i += 1
            blocks.append({"type": "ol", "items": items})
            continue
        if stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**"):
            blocks.append({"type": "p", "text": stripped.strip("*"), "italic": True})
        else:
            blocks.append({"type": "p", "text": stripped, "italic": False})
        i += 1
    return blocks


def diagram_for(code: str, diagrams: dict[str, Path]):
    if "Phase0_Discovery" in code:
        return diagrams["phases"], "Figure 1. Release sequence. Phase 1 is the first public build. Later phases start after the previous phase is accepted."
    if "subgraph clients" in code:
        return diagrams["architecture"], "Figure 2. Application architecture. Nutrisign chooses the hosting region and the external providers."
    if "Input_snapshot" in code:
        return diagrams["recommendation"], "Figure 3. Recommendation flow. A hard safety failure, or an unknown market, removes the purchase link."
    return None


def build_docx(source: Path, destination: Path, diagrams: dict[str, Path], kind: str, footer_left: str):
    blocks = parse_blocks(source.read_text(encoding="utf-8"))
    doc = Document()
    configure_styles(doc)
    configure_section(doc.sections[0], footer_left)
    core = doc.core_properties
    core.author = "[Organisation name]"
    core.category = "Client proposal"
    core.subject = "Nutrisign longevity marketplace technical proposal"
    core.comments = "Draft for Nutrisign review. No fees."

    if kind == "srs":
        meta = []
        rest = []
        seen_hr = False
        skipped_title = False
        for block in blocks:
            if not skipped_title and block["type"] == "heading" and block["level"] == 1:
                core.title = block["text"]
                skipped_title = True
                continue
            if not seen_hr:
                if block["type"] == "hr":
                    seen_hr = True
                elif block["type"] == "p":
                    meta.append(block["text"])
                continue
            rest.append(block)
        add_cover(doc, meta)
        add_toc(doc)
        blocks = rest
    elif blocks and blocks[0]["type"] == "heading":
        core.title = blocks[0]["text"]

    for block in blocks:
        if block["type"] == "heading":
            level = block["level"] - 1 if kind == "srs" and block["level"] > 1 else block["level"]
            add_heading_styled(doc, block["text"], max(1, min(level, 3)))
        elif block["type"] == "p":
            add_body(doc, block["text"], italic=block.get("italic", False))
        elif block["type"] == "ul":
            for item in block["items"]:
                add_list_item(doc, item, None)
        elif block["type"] == "ol":
            for number, item in block["items"]:
                add_list_item(doc, item, number)
        elif block["type"] == "table":
            add_table(doc, block["rows"])
        elif block["type"] == "hr":
            rule = doc.add_paragraph()
            rule.paragraph_format.space_after = Pt(4)
            add_bottom_border(rule, "D5DDD8", "8")
        elif block["type"] == "code":
            found = diagram_for(block["text"], diagrams) if block["lang"] == "mermaid" else None
            if found:
                add_picture(doc, found[0], found[1])

    destination.parent.mkdir(parents=True, exist_ok=True)
    doc.save(destination)


def export_pdfs(pairs: list[tuple[Path, Path]]):
    import win32com.client

    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        for docx_path, pdf_path in pairs:
            document = word.Documents.Open(str(docx_path), ConfirmConversions=False, ReadOnly=False, AddToRecentFiles=False)
            try:
                if document.TablesOfContents.Count:
                    document.TablesOfContents(1).Update()
                document.Fields.Update()
                document.Repaginate()
                document.ExportAsFixedFormat(
                    OutputFileName=str(pdf_path),
                    ExportFormat=17,
                    OpenAfterExport=False,
                    OptimizeFor=0,
                    CreateBookmarks=1,
                )
                print(f"PDF  {pdf_path.name}  pages={document.ComputeStatistics(2)}")
            finally:
                document.Close(SaveChanges=True)
    finally:
        word.Quit()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    diagrams = make_diagrams()
    jobs = [
        (ROOT / "Nutrisign_Cover_Note_Next_Steps.md", OUT / "Nutrisign_Cover_Note_Next_Steps.docx", "letter", "Cover note  ·  Draft  ·  10 December 2026      "),
        (ROOT / "Nutrisign_SRS_Technical_Proposal_v0.1.md", OUT / "Nutrisign_SRS_Technical_Proposal_v0.1.docx", "srs", "Technical proposal v0.1  ·  Draft for review      "),
        (ROOT / "Nutrisign_Phase0_Workshop_Agenda.md", OUT / "Nutrisign_Phase0_Workshop_Agenda.docx", "letter", "Phase 0 workshop agenda  ·  10 December 2026      "),
    ]
    pairs = []
    for source, destination, kind, footer in jobs:
        build_docx(source, destination, diagrams, kind, footer)
        pairs.append((destination, destination.with_suffix(".pdf")))
        print(f"DOCX {destination.name}")
    export_pdfs(pairs)


if __name__ == "__main__":
    main()
