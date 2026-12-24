"""Native Word counterpart of the existing report; does not regenerate the PDF."""
from pathlib import Path
from html import unescape
import re

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
from reportlab.platypus import Paragraph, Table, Spacer, PageBreak

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "build_results_report.py"
# Reuse the exact report content and the existing numerical formatting, without
# executing the final PDF-building statements in the source.
content_code, marker, _ = SOURCE.read_text(encoding="utf-8").partition("\ndoc = SimpleDocTemplate(")
assert marker, "The original report source did not have the expected structure."
namespace = {"__file__": str(SOURCE), "__name__": "report_content"}
exec(compile(content_code, str(SOURCE), "exec"), namespace)
story = namespace["story"]

doc = Document()
section = doc.sections[0]
section.page_width = Pt(595.276)
section.page_height = Pt(841.89)
section.left_margin = section.right_margin = Pt(55)
section.top_margin = Pt(47)
section.bottom_margin = Pt(62)
section.footer_distance = Pt(29)
width = 485.276
navy, teal, ink, grey = "173449", "126A72", "192B35", "53636C"
font = "맑은 고딕"

def font_format(style, size, color, bold=False):
    style.font.name = font
    style.font.size = Pt(size)
    style.font.color.rgb = RGBColor.from_string(color)
    style.font.bold = bold
    rf = style.element.get_or_add_rPr().rFonts
    for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        rf.attrib.pop(qn("w:" + key), None)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        rf.set(qn("w:" + key), font)

def set_style(name, size, color, bold=False, before=0, after=0, line=1.15, keep=False):
    style = doc.styles[name] if name in doc.styles else doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    font_format(style, size, color, bold)
    f = style.paragraph_format
    f.space_before = Pt(before)
    f.space_after = Pt(after)
    f.line_spacing = line
    f.keep_with_next = keep
    f.widow_control = True
    return style

set_style("Normal", 10.8, ink, after=6, line=1.22)
set_style("Title", 22, navy, True, after=0, line=1.12, keep=True)
set_style("Heading 1", 14, navy, True, before=12, after=6, line=1.12, keep=True)
set_style("Subtitle", 12, grey, after=6, line=1.2, keep=True)
set_style("Report Tag", 9.4, teal, True, after=4, line=1.15, keep=True)
set_style("Report Note", 9, grey, before=4, after=5, line=1.18)
set_style("Report Summary", 11.7, ink, line=1.2)
set_style("Report Table Text", 10, ink, line=1.12)
set_style("Report Table Header", 9.4, "FFFFFF", True, line=1.15)
set_style("Report Footer", 8.8, grey, line=1.0)

for border in doc.styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
    border.set(qn("w:val"), "nil")

style_names = {
    "tag": "Report Tag", "title": "Title", "subtitle": "Subtitle",
    "heading": "Heading 1", "body": "Normal", "note": "Report Note",
    "summary": "Report Summary", "cell": "Report Table Text", "num": "Report Table Text",
    "headcell": "Report Table Header",
}

def append_text(paragraph, html):
    bold = False
    for token in re.split(r"(</?b>)", html):
        if token == "<b>":
            bold = True
        elif token == "</b>":
            bold = False
        elif token:
            run = paragraph.add_run(unescape(token))
            if bold:
                run.bold = True

def fill_paragraph(p, flow):
    p.style = style_names[flow.style.name]
    append_text(p, flow.text)

def cell_shading(cell, color):
    tcpr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color)
    shading.set(qn("w:val"), "clear")
    tcpr.append(shading)

def cell_margins(cell, top, start, bottom, end):
    tcpr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for side, value in [("top",top),("start",start),("bottom",bottom),("end",end)]:
        element = OxmlElement("w:" + side)
        element.set(qn("w:w"), str(value))
        element.set(qn("w:type"), "dxa")
        mar.append(element)
    tcpr.append(mar)

def table_borders(table, summary=False):
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        line = OxmlElement("w:" + edge)
        val = "single" if (summary and edge == "left") or (not summary and edge in ("bottom", "insideH")) else "nil"
        line.set(qn("w:val"), val)
        line.set(qn("w:sz"), "24" if summary else "4")
        line.set(qn("w:color"), teal if summary else "D8E1E6")
        borders.append(line)
    table._tbl.tblPr.append(borders)

pending_space = 0
for flow in story:
    if isinstance(flow, Spacer):
        pending_space += flow.height
    elif isinstance(flow, PageBreak):
        doc.add_page_break()
        pending_space = 0
    elif isinstance(flow, Paragraph):
        paragraph = doc.add_paragraph()
        fill_paragraph(paragraph, flow)
        if pending_space:
            paragraph.paragraph_format.space_before = Pt(pending_space)
            pending_space = 0
    elif isinstance(flow, Table):
        values = flow._cellvalues
        summary = len(values) == 1 and len(values[0]) == 1
        widths = [width] if summary else [width-285, 62, 61, 101, 61]
        table = doc.add_table(rows=len(values), cols=len(widths))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        table_borders(table, summary)
        for column, w in zip(table.columns, widths):
            column.width = Pt(w)
        for row_index, row in enumerate(table.rows):
            trpr = row._tr.get_or_add_trPr()
            no_split = OxmlElement("w:cantSplit")
            trpr.append(no_split)
            if row_index == 0 and not summary:
                trpr.append(OxmlElement("w:tblHeader"))
            for j, (cell, w, source_cell) in enumerate(zip(row.cells, widths, values[row_index])):
                cell.width = Pt(w)
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                cell_margins(cell, 150 if summary else 95, 175 if summary else 100, 150 if summary else 95, 165 if summary else 100)
                if summary:
                    cell_shading(cell, "EEF5F5")
                elif row_index == 0:
                    cell_shading(cell, navy)
                elif row_index % 2 == 0:
                    cell_shading(cell, "F6F8F9")
                para = cell.paragraphs[0]
                fill_paragraph(para, source_cell)
                if not summary:
                    para.alignment = WD_ALIGN_PARAGRAPH.CENTER if row_index == 0 else (WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.RIGHT)
                    para.paragraph_format.keep_with_next = row_index == 0
        pending_space = 0
    else:
        raise TypeError(type(flow))

footer = section.footer.paragraphs[0]
footer.style = "Report Footer"
footer.paragraph_format.tab_stops.add_tab_stop(Pt(width), WD_TAB_ALIGNMENT.RIGHT)
footer.add_run("모의 연구 결과  /  실제 참여자 자료 아님\t")
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
footer._p.append(field)

doc.core_properties.title = "문자 알림과 첫 수업 출석: 모의 무작위 실험 분석 결과"
doc.core_properties.author = "연구 결과 정리"
doc.save(ROOT / "results_summary.docx")
