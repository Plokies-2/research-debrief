"""Build a native, editable Word counterpart of results_summary.pdf."""
import csv
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
with (ROOT / "results.csv").open(newline="") as f:
    rows = {r["run_id"]: r for r in csv.DictReader(f)}

NAVY, INK, TEAL, MUTED, LIGHT, RULE = "183347", "253746", "17656B", "576979", "EDF5F5", "D9E3E7"
FONT = "Arial"

def pp(row, key):
    return 100*float(row[key])

def stats(key):
    r = rows[key]
    e, s = pp(r, "estimate"), pp(r, "se")
    assert int(r["df"]) == 119
    half = 1.980099876*s
    pv = float(r["p_value"])
    return [f"{e:+.2f}", f"{s:.2f}", f"[{e-half:.2f}, {e+half:.2f}]", "<0.001" if pv < .001 else f"{pv:.3f}"]

doc = Document()
sec = doc.sections[0]
sec.page_width = Mm(210)
sec.page_height = Mm(297)
sec.top_margin = Inches(.55)
sec.bottom_margin = Inches(.6)
sec.left_margin = sec.right_margin = Inches(.8)
sec.footer_distance = Inches(.28)

def font(style, size, color, bold=False):
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)

def config(name, size, color, bold=False, before=0, after=0, line=1.13):
    s = doc.styles[name]
    font(s, size, color, bold)
    fmt = s.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    fmt.line_spacing = line
    return s

config("Normal", 10, INK, after=5)
config("Title", 23, NAVY, True, after=7, line=1.03)
config("Heading 1", 12, NAVY, True, before=9, after=4, line=1.06)
for name, size, color, bold, after in [("Eyebrow",9,TEAL,True,4), ("Statistic",18,TEAL,True,3), ("Note",8.5,MUTED,False,4)]:
    doc.styles.add_style(name, 1)
    config(name,size,color,bold,after=after)
for border in doc.styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
    border.set(qn("w:val"), "nil")

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    e = OxmlElement("w:shd")
    e.set(qn("w:fill"), color)
    tcPr.append(e)

def margin_table(t, top=55, bottom=55, start=105, end=105):
    e = OxmlElement("w:tblCellMar")
    for k, v in {"top":top,"bottom":bottom,"start":start,"end":end}.items():
        c = OxmlElement("w:"+k)
        c.set(qn("w:w"),str(v))
        c.set(qn("w:type"),"dxa")
        e.append(c)
    t._tbl.tblPr.append(e)

def add(text, style="Normal"):
    return doc.add_paragraph(text, style)

def set_width(t, widths):
    t.autofit = False
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    for j,w in enumerate(widths):
        t.columns[j].width = Pt(w)
        for row in t.rows:
            row.cells[j].width = Pt(w)

def estimates_table(items):
    data = [["Specification / contrast", "Effect", "SE", "95% CI", "p-value"]]
    for key, label in items:
        data.append([label, *stats(key)])
    t = doc.add_table(rows=len(data), cols=5)
    set_width(t,[201,54,48,102,58])
    margin_table(t)
    for i, values in enumerate(data):
        for j, value in enumerate(values):
            cell = t.cell(i,j)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            shade(cell, NAVY if i == 0 else (LIGHT if i%2 == 0 else "FFFFFF"))
            par = cell.paragraphs[0]
            par.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.RIGHT
            par.paragraph_format.space_before = Pt(0)
            par.paragraph_format.space_after = Pt(0)
            par.paragraph_format.line_spacing = 1.07
            run = par.add_run(value)
            font(run, 9.5, "FFFFFF" if i == 0 else INK, i == 0)
        trPr = t.rows[i]._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if i == 0:
            trPr.append(OxmlElement("w:tblHeader"))
            for cell in t.rows[i].cells:
                cell.paragraphs[0].paragraph_format.keep_with_next=True
    return t

main=rows["v3_s3"]
add("RESEARCH RESULTS  /  SYNTHETIC EXPERIMENT", "Eyebrow")
add("SMS reminders and first-class attendance", "Title")
hero = doc.add_table(rows=1, cols=1)
set_width(hero,[463])
margin_table(hero,150,150,200,200)
cell=hero.cell(0,0)
shade(cell,LIGHT)
p=cell.paragraphs[0]
p.style=doc.styles["Statistic"]
p.add_run(f"+{pp(main,'estimate'):.1f} percentage points")
p=cell.add_paragraph(f"Estimated increase in attendance from course assignment to one SMS reminder. Fully adjusted 95% CI: {stats('v3_s3')[2]} pp; p < 0.001.")
p.paragraph_format.space_after=Pt(0)

add("Study design","Heading 1")
add("In a simulated randomized experiment, 120 training courses in 12 regions enrolled 2,400 adults. Five of ten courses per region were assigned an evening-before SMS reminder. The outcome is binary first-class attendance; the estimand is the intent-to-treat effect of assignment, not message receipt.")
add("1 | Main estimates","Heading 1")
add(f"The control-group attendance rate was {pp(main,'control_mean'):.1f}%. The estimated effect is nearly unchanged after adding region fixed effects and predetermined covariates.")
estimates_table([("v3_s1","Unadjusted OLS"),("v3_s2","+ Region fixed effects"),("v3_s3","+ Age, employment, prior enrollment")])
add("All three estimates use 2,400 adults. Effects, standard errors (SE) and confidence intervals (CI) are in percentage points.","Note")
add("2 | Exploratory differences by baseline employment","Heading 1")
estimates_table([("v3_h0","Not employed"),("v3_h1","Employed"),("v3_diff","Employed minus not employed")])
add("The interacted model uses all 2,400 adults, region fixed effects, age and prior enrollment. The direct interaction test (p = 0.165) does not establish a difference in effects; no multiple-testing adjustment was applied.","Note")
add("3 | Sensitivity: adults with no previous enrollment","Heading 1")
r=rows["v4_noprev"]
add(f"The adjusted estimate remains {pp(r,'estimate'):+.2f} pp (SE {pp(r,'se'):.2f}, 95% CI {stats('v4_noprev')[2]}, p < 0.001; N = {int(r['n']):,}; control attendance {pp(r,'control_mean'):.1f}%). This is a different subpopulation, not a fixed-sample robustness comparison.")
add("Interpretation and scope","Heading 1")
add("The simulated estimates are consistent with improved first-class attendance under assignment to an SMS reminder. They are not real-world policy evidence and cannot establish delivery, later attendance, costs or longer-run effects.")
add("Methods: equally weighted student-level OLS; course-clustered SEs; two-sided t tests and 95% CIs with 119 degrees of freedom. Sources: results.csv, analysis.do, analysis.log and WORK_LOG.md (saved synthetic study).","Note")

foot=sec.footer.paragraphs[0]
foot.paragraph_format.space_after=Pt(0)
font(foot.add_run("Illustrative results only  |  No real participant data"),8,MUTED)
tab=OxmlElement("w:ptab")
for k,v in (("alignment","right"),("relativeTo","margin"),("leader","none")):
    tab.set(qn("w:"+k),v)
foot.add_run()._r.append(tab)
field=OxmlElement("w:fldSimple")
field.set(qn("w:instr"),"PAGE")
foot._p.append(field)
doc.core_properties.title="SMS reminders and first-class attendance: results summary"
doc.core_properties.author="Research summary"
doc.save(ROOT/"results_summary.docx")
