"""Script PDF for a clean video: header with logos, video info, then the spoken lines (time, speaker, text).
usage: python script_pdf.py <script.json> <out.pdf>
script.json: {"title", "subtitle", "video", "duration", "speakers": {code: [name, role]}, "lines": [{"t": s, "spk": code, "text"}]}
"""
import json, os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/crosextra"
pdfmetrics.registerFont(TTFont("Body", f"{FD}/Carlito-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Bold", f"{FD}/Carlito-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Ital", f"{FD}/Carlito-Italic.ttf"))
MIC_BLUE, MIC_GREEN, INK, MUTED = colors.HexColor("#104E8C"), colors.HexColor("#3AA436"), colors.HexColor("#1A2230"), colors.HexColor("#6B7686")
SPK_COL = {"Y": MIC_BLUE, "P": MIC_GREEN}
URBAN = os.path.join(HERE, "..", "podcast-acl-1", "assets", "logo_src.jpg")
MIC = os.path.join(HERE, "..", "podcast-acl-1", "assets", "healing_mic_logo.jpg")


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def main(src, out):
    d = json.load(open(src))
    st = {
        "title": ParagraphStyle("t", fontName="Bold", fontSize=22, leading=26, textColor=INK),
        "sub": ParagraphStyle("s", fontName="Body", fontSize=12.5, leading=16, textColor=MUTED),
        "meta": ParagraphStyle("m", fontName="Body", fontSize=10.5, leading=14, textColor=INK),
        "time": ParagraphStyle("tm", fontName="Body", fontSize=10, leading=15, textColor=MUTED),
        "body": ParagraphStyle("b", fontName="Body", fontSize=12, leading=16, textColor=INK),
        "foot": ParagraphStyle("f", fontName="Ital", fontSize=9.5, leading=13, textColor=MUTED),
    }
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
                            title=d["title"], author="Urban Sports & Rehab Centre")
    from PIL import Image as PI
    def logo(p, h):
        w, hh = PI.open(p).size
        return Image(p, width=h * w / hh, height=h)
    head = Table([[logo(MIC, 20 * mm), "", logo(URBAN, 20 * mm)]], colWidths=[40 * mm, None, 40 * mm])
    head.setStyle(TableStyle([("ALIGN", (0, 0), (0, 0), "LEFT"), ("ALIGN", (2, 0), (2, 0), "RIGHT"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                              ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story = [head, Spacer(1, 6 * mm), Paragraph(d["title"], st["title"]), Spacer(1, 1.5 * mm), Paragraph(d["subtitle"], st["sub"]),
             Spacer(1, 4 * mm)]
    spk = " &nbsp;·&nbsp; ".join(f"<font name='Bold'>{n}</font>, {r}" for n, r in d["speakers"].values())
    story += [Paragraph(f"<font name='Bold'>Video:</font> {d['video']} &nbsp;&nbsp; <font name='Bold'>Duration:</font> {mmss(d['duration'])}", st["meta"]),
              Paragraph(f"<font name='Bold'>Speakers:</font> {spk}", st["meta"]), Spacer(1, 5 * mm)]
    rows, styles = [], []
    for i, ln in enumerate(d["lines"]):
        name = d["speakers"][ln["spk"]][0]
        col = SPK_COL.get(ln["spk"], INK).hexval()[2:]
        rows.append([Paragraph(mmss(ln["t"]), st["time"]),
                     Paragraph(f"<font name='Bold' color='#{col}'>{name}</font>", st["body"]),
                     Paragraph(ln["text"], st["body"])])
        if i % 2 == 0:
            styles.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F3F6F9")))
    tbl = Table(rows, colWidths=[13 * mm, 32 * mm, None], repeatRows=0)
    tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                             ("LEFTPADDING", (0, 0), (-1, -1), 5)] + styles))
    story += [tbl, Spacer(1, 6 * mm),
              Paragraph("The Healing Mic, a podcast by Urban Sports &amp; Rehab Centre, Taman Mount Austin, Johor Bahru · WhatsApp 017-800 8083", st["foot"])]
    doc.build(story)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
