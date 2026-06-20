"""Template: build a per-plan meal-prep PDF with reportlab.

Each meal shows a x N batch line and a 1-day ingredient table (qty, P, C, F,
subtotal). Edit PLAN below (or import build_plan from your own script).
Run: python pdf_builder.py  ->  writes plan.pdf
Then render a page to PNG (pdftoppm -png -r 95 plan.pdf out) and view it.

Avoid Unicode arrows / checkbox / sub-superscript glyphs: reportlab base
fonts render them wrong. Use middot for separators; checkboxes are drawn.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, ListFlowable, ListItem, HRFlowable,
                                KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_RIGHT

INK = colors.HexColor("#1f2328"); GREY = colors.HexColor("#5b636e")
RED = colors.HexColor("#c0392b"); LIGHT = colors.HexColor("#f5f3ee")
BORDER = colors.HexColor("#e3e1db")
ss = getSampleStyleSheet()


def S(name, **kw):
    return ParagraphStyle(name, parent=ss["Normal"], **kw)


H1 = ParagraphStyle("H1", parent=ss["Title"], fontSize=20, textColor=INK, alignment=0, leading=24, spaceAfter=2)
SUB = S("SUB", fontSize=10.5, textColor=GREY, spaceAfter=8)
MEAL = S("MEAL", fontSize=11.5, textColor=INK, leading=14)
MAC = S("MAC", fontSize=9.5, textColor=GREY, alignment=TA_RIGHT)
BATCH = S("BATCH", fontSize=9.6, textColor=INK, backColor=LIGHT, borderPadding=(5, 6, 5, 6), leading=13, spaceBefore=3, spaceAfter=4)
STEP = S("STEP", fontSize=9.6, textColor=colors.HexColor("#353b43"), leading=13)
NOTE = S("NOTE", fontSize=9.5, textColor=colors.HexColor("#6b5b1e"), backColor=colors.HexColor("#fff8e6"), borderColor=colors.HexColor("#f0e2b6"), borderWidth=0.6, borderPadding=(6, 7, 6, 7), leading=13, spaceBefore=4, spaceAfter=6)
SH = S("SH", fontSize=9, textColor=colors.HexColor("#7a828d"), spaceBefore=6, spaceAfter=2)
ITEM = S("ITEM", fontSize=10, textColor=INK, leading=13)
TH = S("TH", fontSize=8, textColor=colors.HexColor("#7a828d"), leading=10)
THr = ParagraphStyle("THr", parent=TH, alignment=TA_RIGHT)
TD = S("TD", fontSize=8.6, textColor=INK, leading=11)
TDr = ParagraphStyle("TDr", parent=TD, alignment=TA_RIGHT)
DAYTOT = S("DAYTOT", fontSize=10.5, textColor=INK, alignment=TA_RIGHT, spaceBefore=4)


def mac(p, c, f):
    return ('<font color="#c0392b"><b>%d P</b></font>  '
            '<font color="#1e7e57"><b>%d C</b></font>  '
            '<font color="#b5820a"><b>%d F</b></font>' % (round(p), round(c), round(f)))


def checkbox():
    t = Table([[""]], colWidths=[3.6 * mm], rowHeights=[3.6 * mm])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, colors.HexColor("#9aa1ab")),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    return t


def deal_tag():
    t = Table([[Paragraph('<font color="white" size=7><b>DEAL</b></font>', ss["Normal"])]], colWidths=[14 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), RED), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1), ("LEFTPADDING", (0, 0), (-1, -1), 2),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
    return t


def day_table(items):
    """items: list of (name, display_qty, P, C, F)."""
    head = [Paragraph("1-DAY INGREDIENT", TH), Paragraph("QTY", THr),
            Paragraph("P", THr), Paragraph("C", THr), Paragraph("F", THr)]
    rows = [head]; sp = sc = sf = 0
    for nm, q, p, c, f in items:
        sp += p; sc += c; sf += f
        rows.append([Paragraph(nm, TD), Paragraph(q, TDr),
                     Paragraph("%.1f" % p, TDr), Paragraph("%.1f" % c, TDr), Paragraph("%.1f" % f, TDr)])
    rows.append([Paragraph("<b>Meal subtotal</b>", TD), Paragraph("", TDr),
                 Paragraph("<b>%.0f</b>" % sp, TDr), Paragraph("<b>%.0f</b>" % sc, TDr), Paragraph("<b>%.0f</b>" % sf, TDr)])
    t = Table(rows, colWidths=[88 * mm, 24 * mm, 17 * mm, 17 * mm, 17 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f0eee9")),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#f7f6f3")),
        ("LINEBELOW", (0, 0), (-1, 0), 0.5, BORDER),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, colors.HexColor("#ededed")),
        ("LINEABOVE", (0, -1), (-1, -1), 0.5, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    return t, (sp, sc, sf)


def build_plan(out_path, plan):
    """plan = dict(title, subtitle, target=(P,C,F), note(optional),
    meals=[dict(slot,name,batch,items=[(name,qty,P,C,F)],steps=[...])],
    storage, shop={category:[(name,qty,is_deal)]})."""
    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                            topMargin=14 * mm, bottomMargin=13 * mm)
    story = []
    tg = plan["target"]
    story.append(Paragraph(plan["title"], H1))
    story.append(Paragraph(plan.get("subtitle", ""), SUB))
    story.append(HRFlowable(width="100%", thickness=1, color=BORDER, spaceAfter=8))
    if plan.get("note"):
        story.append(Paragraph(plan["note"], NOTE))
    gt = [0, 0, 0]
    for meal in plan["meals"]:
        block = []
        tbl, (sp, sc, sf) = day_table(meal["items"])
        for i in range(3):
            gt[i] += (sp, sc, sf)[i]
        hdr = Table([[Paragraph('<font size=8 color="#9aa1ab">%s</font><br/><b>%s</b>'
                                % (meal["slot"].upper(), meal["name"]), MEAL),
                      Paragraph(mac(sp, sc, sf), MAC)]], colWidths=[112 * mm, 52 * mm])
        hdr.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
        block += [hdr, Paragraph("<b>x N batch:</b> " + meal["batch"], BATCH), tbl, Spacer(1, 3)]
        block.append(ListFlowable([ListItem(Paragraph(s, STEP), leftIndent=10) for s in meal["steps"]],
                                  bulletType="1", start="1", leftIndent=14, bulletColor=GREY))
        block.append(Spacer(1, 8))
        story.append(KeepTogether(block))
    story.append(Paragraph("Per day total: " + mac(*gt) + " &middot; target %d / %d / %d" % tg, DAYTOT))
    if plan.get("storage"):
        story.append(Paragraph("<b>Storage:</b> " + plan["storage"], NOTE))
    story.append(HRFlowable(width="100%", thickness=1, color=BORDER, spaceBefore=2, spaceAfter=6))
    story.append(Paragraph("Shopping list", ParagraphStyle("H2", parent=ss["Heading2"], fontSize=13, textColor=INK)))
    for cat, items in plan.get("shop", {}).items():
        story.append(Paragraph(cat.upper(), SH))
        rows = [[checkbox(), Paragraph('%s <font color="#6b727b">&mdash; %s</font>' % (nm, q), ITEM),
                 deal_tag() if d else Paragraph("", ITEM)] for nm, q, d in items]
        t = Table(rows, colWidths=[7 * mm, 141 * mm, 16 * mm])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#ececec")),
                               ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                               ("LEFTPADDING", (0, 0), (0, -1), 0)]))
        story.append(t)
    doc.build(story)
    return out_path


if __name__ == "__main__":
    demo = {
        "title": "Plan C — Oven-baked salmon menu",
        "subtitle": "Cook once, eat for 4 days &middot; weigh everything raw",
        "target": (180, 180, 55),
        "note": "Calibrated to the user's tracker; values are raw weights.",
        "meals": [
            {"slot": "Lunch", "name": "Chicken + bulgur + feta salad",
             "batch": "640 g chicken (raw) &middot; 220 g bulgur (dry) &middot; 120 g feta &middot; 16 g oil",
             "items": [("Chicken breast (raw)", "160 g", 37.4, 0.0, 2.9),
                       ("Bulgur (dry)", "55 g", 6.7, 41.5, 1.0),
                       ("Feta 10%", "30 g", 4.0, 0.4, 3.6),
                       ("Olive oil", "4 g", 0.0, 0.0, 4.8)],
             "steps": ["Marinate and bake chicken; slice.", "Boil bulgur; cool.",
                       "Build 4 boxes with feta + lemon."]},
        ],
        "storage": "Chicken and bulgur keep 4 days chilled.",
        "shop": {"Protein": [("Chicken breast (raw)", "~640 g", False),
                             ("Feta 10%", "120 g", True)],
                 "Carbs": [("Bulgur (dry)", "220 g", False)]},
    }
    build_plan("plan.pdf", demo)
    print("wrote plan.pdf")
