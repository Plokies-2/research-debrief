from pathlib import Path
import csv

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
)


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "문자_알림과_첫_수업_출석_분석결과.pdf"
FONT = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Malgun", str(FONT / "malgun.ttf")))
pdfmetrics.registerFont(TTFont("MalgunBold", str(FONT / "malgunbd.ttf")))
pdfmetrics.registerFontFamily("Malgun", normal="Malgun", bold="MalgunBold")

with (ROOT / "results.csv").open(encoding="utf-8-sig", newline="") as f:
    results = {r["run_id"]: r for r in csv.DictReader(f)}

NAVY = colors.HexColor("#173449")
TEAL = colors.HexColor("#126A72")
INK = colors.HexColor("#192B35")
GREY = colors.HexColor("#53636C")
LINE = colors.HexColor("#D8E1E6")
PALE = colors.HexColor("#EEF5F5")
W = A4[0] - 98

styles = {
    "tag": ParagraphStyle("tag", fontName="MalgunBold", fontSize=9.4, leading=13, textColor=TEAL),
    "title": ParagraphStyle("title", fontName="MalgunBold", fontSize=23, leading=31, textColor=NAVY),
    "subtitle": ParagraphStyle("subtitle", fontName="Malgun", fontSize=12, leading=19, textColor=GREY),
    "heading": ParagraphStyle("heading", fontName="MalgunBold", fontSize=14, leading=21, textColor=NAVY, spaceBefore=17, spaceAfter=8, keepWithNext=True),
    "body": ParagraphStyle("body", fontName="Malgun", fontSize=10.8, leading=17.7, textColor=INK, spaceAfter=7, wordWrap="CJK"),
    "note": ParagraphStyle("note", fontName="Malgun", fontSize=9, leading=14.2, textColor=GREY, spaceAfter=5, wordWrap="CJK"),
    "summary": ParagraphStyle("summary", fontName="Malgun", fontSize=11.7, leading=19.5, textColor=INK, wordWrap="CJK"),
    "cell": ParagraphStyle("cell", fontName="Malgun", fontSize=10, leading=14, textColor=INK, wordWrap="CJK"),
    "num": ParagraphStyle("num", fontName="Malgun", fontSize=10, leading=14, textColor=INK, alignment=TA_RIGHT),
    "headcell": ParagraphStyle("headcell", fontName="MalgunBold", fontSize=9.4, leading=13.2, textColor=colors.white, alignment=TA_CENTER),
}

def p(s, style="body"):
    return Paragraph(s, styles[style])

def effect(row):
    return 100 * float(row["estimate"])

def se(row):
    return 100 * float(row["se"])

def ci(row):
    assert int(row["df"]) == 119
    # Two-sided t critical value for 95% CI, df = 119.
    margin = 1.980099876 * se(row)
    return effect(row) - margin, effect(row) + margin

def ci_text(row):
    lo, hi = ci(row)
    return f"[{lo:.2f}, {hi:.2f}]"

def pval(row):
    value = float(row["p_value"])
    return "&lt;0.001" if value < 0.001 else f"{value:.3f}"

def stats(row):
    return [f"{effect(row):.2f}", f"{se(row):.2f}", ci_text(row), pval(row)]

def summary_box(text):
    table = Table([[p(text, "summary")]], colWidths=[W])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), PALE),
        ("LINEBEFORE", (0,0), (0,0), 3, TEAL),
        ("LEFTPADDING", (0,0), (-1,-1), 14),
        ("RIGHTPADDING", (0,0), (-1,-1), 14),
        ("TOPPADDING", (0,0), (-1,-1), 12),
        ("BOTTOMPADDING", (0,0), (-1,-1), 12),
    ]))
    return table

def result_table(labels, keys):
    header = ["분석 사양", "효과 (%p)", "표준오차", "95% 신뢰구간", "p값"]
    data = [[p(x, "headcell") for x in header]]
    for label, key in zip(labels, keys):
        row = results[key]
        data.append([p(label, "cell")] + [p(x, "num") for x in stats(row)])
    table = Table(data, colWidths=[W-291, 65, 64, 101, 61], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), NAVY),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F6F8F9")]),
        ("LINEBELOW", (0,1), (-1,-1), 0.55, LINE),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 9),
        ("BOTTOMPADDING", (0,0), (-1,-1), 9),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ]))
    return table

def footer(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setStrokeColor(LINE)
    canvas.line(49, 47, width-49, 47)
    canvas.setFont("Malgun", 8.8)
    canvas.setFillColor(GREY)
    canvas.drawString(49, 31, "모의 연구 결과  /  실제 참여자 자료 아님")
    canvas.drawRightString(width-49, 31, str(doc.page))
    canvas.restoreState()

main = results["v3_s3"]
sub = results["v4_noprev"]
base = results["v3_s1"]

story = [
    p("모의 무작위 실험 분석 결과", "tag"), Spacer(1, 9),
    p("문자 알림과 첫 수업 출석", "title"),
    p("수업 전날 저녁 SMS 1회 배정의 효과", "subtitle"), Spacer(1, 15),
    summary_box(f"<b>핵심 결과:</b> 사전 특성을 통제한 모형에서 문자 알림 배정은 첫 수업 출석률을 <b>{effect(main):.2f}%p</b> 높였다(95% 신뢰구간: {ci_text(main)}%p, p&lt;0.001). 다른 전체 표본 사양에서도 거의 같은 결과가 나타났다."),
    p("1. 연구 설계", "heading"),
    p("12개 가상 지역에 각각 10개 교육과정을 두고, 지역마다 5개 과정에 문자 알림을 무작위로 배정했다. 과정당 등록 성인 20명으로 총 120개 과정, 2,400명이며 처치군과 대조군은 각 1,200명이다."),
    p("결과변수는 등록 성인의 첫 예정 수업 출석 여부(0/1)이다. 모든 등록자를 포함하며, 실제 문자 수신 여부가 아니라 과정 단위 배정의 효과(ITT)를 추정한다. 개인 관측치에 동일 가중치를 부여한 OLS(선형확률모형)를 사용한다."),
    p("2. 전체 표본 추정 결과", "heading"),
    result_table(["(1) 비조정 OLS", "(2) 지역 고정효과", "(3) 지역 고정효과 + 사전 특성"], ["v3_s1", "v3_s2", "v3_s3"]),
    Spacer(1, 7),
    p("주: 모든 모형 N=2,400, 과정 단위 군집 120개, 대조군 평균 출석률 44.50%. (3)은 연령, 기초 고용 여부, 과거 등록 여부를 추가 통제한다. 표준오차는 과정 단위 군집화했으며 신뢰구간과 양측 p값은 t 분포(자유도 119)를 사용했다. 효과, 표준오차, 신뢰구간의 단위는 %p이다.", "note"),
    p(f"비조정 모형에서 대조군 출석률은 {100*float(base['control_mean']):.2f}%, 처치군은 {100*float(base['control_mean'])+effect(base):.2f}%였다. 지역 고정효과와 사전 특성을 추가해도 효과는 약 10.9%p로 유지된다."),

    PageBreak(),
    p("추가 분석", "tag"), Spacer(1, 8),
    p("어떤 집단에서 효과가 큰가?", "title"),
    p("3. 기초 고용 여부에 따른 이질성", "heading"),
    p("문자 알림 배정과 기초 고용 여부의 상호작용을 포함한 한 모형에서 집단별 효과와 집단 간 차이를 추정했다."),
    result_table(["기초 미고용", "기초 고용", "고용 - 미고용 (차이)"], ["v3_h0", "v3_h1", "v3_diff"]),
    Spacer(1, 7),
    p("주: 동일 상호작용 모형의 전체 N=2,400. 지역 고정효과, 연령 및 과거 등록 여부를 통제했다. 과정 단위 군집 표준오차(120개, 자유도 119)를 사용했다. 표에 기재된 효과와 표준오차, 신뢰구간은 %p 단위이며 p값은 양측 검정 결과이다. 다중검정 조정은 하지 않았다.", "note"),
    p("고용자에서 효과가 더 크게 추정됐지만, 두 집단의 차이는 5.55%p(p=0.165)로 통계적으로 유의하지 않았다. 집단별 출석 효과가 각각 유의하다는 사실만으로 효과 크기가 서로 다르다고 결론 내릴 수 없다. 이질성 분석은 탐색적 결과이다."),
    p("4. 과거 등록 경험이 없는 표본", "heading"),
    result_table(["과거 등록 경험 없음"], ["v4_noprev"]), Spacer(1, 7),
    p(f"주: N={int(sub['n']):,}, 대조군 평균 출석률 {100*float(sub['control_mean']):.2f}%. 지역 고정효과, 연령, 기초 고용 여부를 통제했다. 과거 등록 여부는 표본 내 불변이므로 제외된다. 과정 군집 120개, 자유도 119. 양측 검정.", "note"),
    p("이 표본에서도 약 10.80%p의 양의 효과가 추정됐다. 단, 분석 대상자가 달라지므로 동일 표본에서 사양만 변경한 검증과는 구분해야 한다."),
    p("5. 해석 범위", "heading"),
    p("이 분석은 가상으로 생성한 데이터에 대한 결과다. 실제 교육 현장에서의 효과나 정책 근거로 해석할 수 없다. 문자 전달·수신 여부, 후속 수업의 출석, 비용 및 장기 효과에 대한 정보도 없다."),
    p("자료 및 재현: WORK_LOG.md, analysis.do, analysis.log, results.csv, synthetic.dta / synthetic.csv.", "note"),
]

doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, leftMargin=49, rightMargin=49,
                        topMargin=45, bottomMargin=63,
                        title="문자 알림과 첫 수업 출석: 모의 무작위 실험 분석 결과",
                        author="연구 결과 정리")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
