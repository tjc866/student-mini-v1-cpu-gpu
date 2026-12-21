# -*- coding: utf-8 -*-
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement

ROOT = Path(r"D:\Tjc\yangchengshi\student-mini-v1-cpu-gpu")
SRC = ROOT / "优化最终报告.md"
OUT = ROOT / "优化最终报告.docx"

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(2.0)
sec.bottom_margin = Cm(2.0)
sec.left_margin = Cm(2.0)
sec.right_margin = Cm(2.0)

def set_font(style_or_run, name="宋体", east="宋体", size=None, bold=None):
    if hasattr(style_or_run, "font"):
        style_or_run.font.name = name
        rpr = style_or_run.element.get_or_add_rPr() if hasattr(style_or_run, "element") else None
        if rpr is not None:
            rfonts = rpr.find(qn("w:rFonts"))
            if rfonts is None:
                rfonts = OxmlElement("w:rFonts")
                rpr.append(rfonts)
            rfonts.set(qn("w:eastAsia"), east)
        if size is not None:
            style_or_run.font.size = Pt(size)
        if bold is not None:
            style_or_run.font.bold = bold
    else:
        style_or_run.font.name = name
        rpr = style_or_run._element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        rfonts.set(qn("w:eastAsia"), east)
        if size is not None:
            style_or_run.font.size = Pt(size)
        if bold is not None:
            style_or_run.font.bold = bold

styles = doc.styles
normal = styles["Normal"]
normal.font.size = Pt(10.5)
set_font(normal, "宋体", "宋体", 10.5)
normal.paragraph_format.line_spacing = 1.25
normal.paragraph_format.space_after = Pt(4)

for name in ["Title", "Heading 1", "Heading 2", "Heading 3"]:
    try:
        st = styles[name]
        set_font(st, "微软雅黑", "微软雅黑", None, True)
    except Exception:
        pass

def add_runs(p, text, base_size=10.5, bold_all=False):
    parts = re.split(r"(\*\*.*?\*\*|`[^`]*`)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) >= 4:
            r = p.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("`") and part.endswith("`") and len(part) >= 2:
            r = p.add_run(part[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(8.5, base_size - 1))
        else:
            r = p.add_run(part)
            if bold_all:
                r.bold = True

def add_heading(text, level=1):
    text = re.sub(r"^#+\s*", "", text).strip()
    p = doc.add_paragraph(style=f"Heading {min(level,3)}")
    add_runs(p, text, base_size=14 if level == 1 else 12)
    return p

def add_table(rows):
    ncols = max(len(r) for r in rows)
    table = doc.add_table(rows=1, cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    hdr = table.rows[0].cells
    for i, celltext in enumerate(rows[0]):
        if i >= ncols:
            break
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        add_runs(p, celltext, base_size=8.5, bold_all=True)
    for row in rows[1:]:
        cells = table.add_row().cells
        for i, celltext in enumerate(row):
            if i >= ncols:
                break
            p = cells[i].paragraphs[0]
            add_runs(p, celltext, base_size=8.5)
    # small cell font
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    if r.font.size is None or r.font.size > Pt(9):
                        r.font.size = Pt(8.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

lines = SRC.read_text(encoding="utf-8").splitlines()
i = 0
title_done = False
while i < len(lines):
    line = lines[i]
    stripped = line.strip()
    if not stripped:
        i += 1
        continue
    # fenced code
    if stripped.startswith("```"):
        i += 1
        code = []
        while i < len(lines) and not lines[i].strip().startswith("```"):
            code.append(lines[i])
            i += 1
        i += 1
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run("\n".join(code))
        r.font.name = "Consolas"
        r.font.size = Pt(8.5)
        continue
    # table
    if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i+1]):
        raw = []
        j = i
        while j < len(lines) and lines[j].strip().startswith("|"):
            raw.append(lines[j].strip())
            j += 1
        rows = []
        for k, rowline in enumerate(raw):
            if k == 1 and re.match(r"^\|[\s:\-|]+\|$", rowline):
                continue
            cells = [c.strip() for c in rowline.strip("|").split("|")]
            rows.append(cells)
        if rows:
            add_table(rows)
        i = j
        continue
    # heading
    if stripped.startswith("#"):
        m = re.match(r"^(#+)\s*(.*)$", stripped)
        level = len(m.group(1))
        text = m.group(2)
        if level == 1 and not title_done and "数字集成电路设计与分析" in text:
            p = doc.add_paragraph(style="Title")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(p, text, base_size=20, bold_all=True)
            title_done = True
        else:
            add_heading(stripped, level)
        i += 1
        continue
    # horizontal rule
    if re.match(r"^-{3,}$", stripped):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "6")
        bottom.set(qn("w:space"), "1")
        bottom.set(qn("w:color"), "999999")
        pBdr.append(bottom)
        pPr.append(pBdr)
        i += 1
        continue
    # blockquote
    if stripped.startswith(">"):
        text = stripped.lstrip(">").strip()
        p = doc.add_paragraph(style="Quote")
        add_runs(p, text, base_size=10)
        i += 1
        continue
    # bullets
    if re.match(r"^[-*]\s+", stripped):
        text = re.sub(r"^[-*]\s+", "", stripped)
        p = doc.add_paragraph(style="List Bullet")
        add_runs(p, text)
        i += 1
        continue
    if re.match(r"^\d+\.\s+", stripped):
        text = re.sub(r"^\d+\.\s+", "", stripped)
        p = doc.add_paragraph(style="List Number")
        add_runs(p, text)
        i += 1
        continue
    # normal paragraph
    p = doc.add_paragraph()
    add_runs(p, stripped)
    i += 1

doc.save(OUT)

# verify
d = Document(OUT)
alltext = "\n".join(p.text for p in d.paragraphs)
assert "技术交底书" in alltext
assert "1.0433" in alltext
assert "107 题" in alltext
print("saved", OUT)
print("paragraphs", len(d.paragraphs), "tables", len(d.tables))
