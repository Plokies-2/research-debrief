"""Generate the one-page research summary from the saved Stata results."""
import csv
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "results_summary.pdf"
with (ROOT / "results.csv").open(newline="") as f:
    rows = {r["run_id"]: r for r in csv.DictReader(f)}

NAVY = colors.HexColor("#183347")
INK = colors.HexColor("#253746")
TEAL = colors.HexColor("#17656B")
MUTED = colors.HexColor("#576979")
LIGHT = colors.HexColor("#EDF5F5")
RULE = colors.HexColor("#D9E3E7")
WHITE = colors.white

styles = {
    "eyebrow": ParagraphStyle("eyebrow", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=TEAL, spaceAfter=5),
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=23, leading=26, textColor=NAVY, spaceAfter=8),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14, textColor=INK, spaceAfter=6),
    "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=NAVY, spaceBefore=10, spaceAfter=4),
    "hero": ParagraphStyle("hero", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=TEAL, spaceAfter=4),
    "callout": ParagraphStyle("callout", fontName="Helvetica", fontSize=10, leading=14, textColor=INK),
    "note": ParagraphStyle("note", fontName="Helvetica", fontSize=8.5, leading=11.5, textColor=MUTED, spaceAfter=5),
}

def p(text, style="body"):
    return Paragraph(text, styles[style])

def pp(r, key):
    return 100 * float(r[key])

def stats(key):
    r = rows[key]
    est, se = pp(r, "estimate"), pp(r, "se")
    # All saved estimates have 119 residual degrees of freedom.
    assert int(r["df"]) == 119
    half = 1.980099876 * se
    pvalue = float(r["p_value"])
    pstring = "<0.001" if pvalue < .001 else f"{pvalue:.3f}"
    return [f"{est:+.2f}", f"{se:.2f}", f"[{est-half:.2f}, {est+half:.2f}]", pstring]

def estimates_table(items):
    data = [["Specification / contrast", "Effect", "SE", "95% CI", "p-value"]]
    for key, label in items:
        data.append([label, *stats(key)])
    t = Table(data, colWidths=[200, 54, 48, 102, 58], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9.5),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("TEXTCOLOR", (0, 1), (-1, -1), INK),
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT]),
        ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, -1), (-1, -1), .5, RULE),
    ]))
    return t

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4, rightMargin=58, leftMargin=58,
    topMargin=39, bottomMargin=44,
    title="SMS reminders and first-class attendance: results summary",
    author="Research summary"
)
main = rows["v3_s3"]
hero_effect = pp(main, "estimate")
hero_ci = stats("v3_s3")[2]
story = [
    p("RESEARCH RESULTS  /  SYNTHETIC EXPERIMENT", "eyebrow"),
    p("SMS reminders and first-class attendance", "title"),
    Table([[[
        p(f"+{hero_effect:.1f} percentage points", "hero"),
        p(f"Estimated increase in attendance from course assignment to one SMS reminder. "
          f"Fully adjusted 95% CI: {hero_ci} pp; p &lt; 0.001.", "callout")
    ]]], colWidths=[462], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ])),
    p("Study design", "section"),
    p("In a simulated randomized experiment, 120 training courses in 12 regions enrolled 2,400 adults. "
      "Five of ten courses per region were assigned an evening-before SMS reminder. "
      "The outcome is binary first-class attendance; the estimand is the intent-to-treat effect of assignment, not message receipt."),
    p("1 | Main estimates", "section"),
    p(f"The control-group attendance rate was {pp(main, 'control_mean'):.1f}%. "
      "The estimated effect is nearly unchanged after adding region fixed effects and predetermined covariates."),
    estimates_table([
        ("v3_s1", "Unadjusted OLS"),
        ("v3_s2", "+ Region fixed effects"),
        ("v3_s3", "+ Age, employment, prior enrollment"),
    ]),
    Spacer(1, 3),
    p("All three estimates use 2,400 adults. Effects, standard errors (SE) and confidence intervals (CI) are in percentage points.", "note"),
    p("2 | Exploratory differences by baseline employment", "section"),
    estimates_table([
        ("v3_h0", "Not employed"),
        ("v3_h1", "Employed"),
        ("v3_diff", "Employed minus not employed"),
    ]),
    Spacer(1, 4),
    p("The interacted model uses all 2,400 adults, region fixed effects, age and prior enrollment. "
      "The direct interaction test (p = 0.165) does not establish a difference in effects; no multiple-testing adjustment was applied.", "note"),
    p("3 | Sensitivity: adults with no previous enrollment", "section"),
    p(f"The adjusted estimate remains {pp(rows['v4_noprev'], 'estimate'):+.2f} pp "
      f"(SE {pp(rows['v4_noprev'], 'se'):.2f}, 95% CI {stats('v4_noprev')[2]}, p &lt; 0.001; "
      f"N = {int(rows['v4_noprev']['n']):,}; control attendance {pp(rows['v4_noprev'], 'control_mean'):.1f}%). "
      "This is a different subpopulation, not a fixed-sample robustness comparison."),
    p("Interpretation and scope", "section"),
    p("The simulated estimates are consistent with improved first-class attendance under assignment to an SMS reminder. "
      "They are not real-world policy evidence and cannot establish delivery, later attendance, costs or longer-run effects."),
    p("Methods: equally weighted student-level OLS; course-clustered SEs; two-sided t tests and 95% CIs with 119 degrees of freedom. "
      "Sources: results.csv, analysis.do, analysis.log and WORK_LOG.md (saved synthetic study).", "note"),
]

def footer(canvas, document):
    w, _ = A4
    canvas.setStrokeColor(RULE)
    canvas.line(58, 32, w - 58, 32)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(58, 20, "Illustrative results only  |  No real participant data")
    canvas.drawRightString(w - 58, 20, str(document.page))

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
