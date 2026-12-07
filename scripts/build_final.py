"""Build the final submission PDFs. Requires ReportLab, svglib, and the milestone ERD renderer."""
from html import escape
from pathlib import Path
import subprocess
import sys

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submissions/final"
OUT.mkdir(parents=True, exist_ok=True)


def slides():
    pdf = Canvas(str(OUT / "Group4_Final_Presentation.pdf"), pagesize=(960, 540), invariant=1)
    pdf.setTitle("CloudNine Systems | Group 4")
    ink = "#202724"
    muted = "#46544E"
    accent = "#20624C"

    def text(x, y, content, size=22, color=ink, bold=False):
        font = "Helvetica-Bold" if bold else "Helvetica"
        assert x + pdf.stringWidth(content, font, size) <= 904, content
        pdf.setFillColor(colors.HexColor(color))
        pdf.setFont(font, size)
        pdf.drawString(x, y, content)

    def rule(y):
        pdf.setStrokeColor(colors.HexColor("#CCD5D0"))
        pdf.line(56, y, 904, y)

    def title(heading):
        text(56, 454, heading, 38, bold=True)

    text(56, 414, "CSCI-UA 60  /  Group 4", 18, accent)
    text(56, 315, "CloudNine Systems", 62, bold=True)
    text(56, 259, "How a server reservation becomes an invoice", 29)
    rule(147)
    text(56, 106, "Gordon Chau, Lujun Lyu, Haochen Zhang, and Yi Wang", 21, muted)
    pdf.showPage()

    title("What we built")
    text(56, 397, "20 SQLite tables, 24,459 synthetic rows, May to October 2026", 21, muted)
    for y, label, detail in [
        (325, "Reservation", "What the client requested, including where it had to run"),
        (260, "Allocation", "Which machine ran it and when it was assigned"),
        (195, "Usage", "What the service measured and which readings were corrected"),
        (130, "Invoice", "How the charge was split across paying accounts"),
    ]:
        text(56, y, label, 24, accent, True)
        text(256, y, detail, 21)
        rule(y - 18)
    text(56, 63, "Nine SQL queries power the Operations and Billing views.", 18, muted)
    pdf.showPage()

    title("Atlas Labs was one assignment short")
    text(56, 399, "Free compute capacity at noon UTC on September 10, 2026", 21, muted)
    for y, location, free in [(325, "Newark", 64), (265, "Ashburn", 48)]:
        text(56, y + 4, location, 23, bold=True)
        pdf.setFillColor(colors.HexColor(accent))
        pdf.rect(190, y, 7 * free, 28, fill=1, stroke=0)
        text(205 + 7 * free, y + 4, f"{free} vCPUs", 21)
    text(56, 173, "Atlas Labs needed two eligible compute assets in Ashburn. It had one.", 23)
    text(56, 115, "CMP-04 took over from CMP-01 at 00:00 UTC on September 11.", 20, muted)
    pdf.showPage()

    title("How two payers split a $60 charge")
    text(56, 398, "September 11 compute usage for Atlas Labs", 21, muted)
    text(56, 334, "100 vCPU-hours estimated", 24)
    text(490, 334, "120 vCPU-hours after correction", 24, accent, True)
    text(56, 283, "120 vCPU-hours at $0.50 per vCPU-hour", 22)
    for x, label in [(56, "Payer"), (545, "Invoice"), (660, "Charge share"), (820, "Credit")]:
        text(x, 227, label, 17, muted, True)
    rule(211)
    for y, payer, invoice, share, credit in [
        (175, "Atlas Labs Billing", "109", "$36.00", "-$3.60"),
        (125, "Northstar Research Foundation Billing", "110", "$24.00", "-$2.40"),
    ]:
        for x, value in [(56, payer), (545, invoice), (660, share), (820, credit)]:
            text(x, y, value, 20)
        rule(y - 16)
    pdf.showPage()

    title("A quick walk through the dashboard")
    pdf.drawImage(str(OUT / "assets/operations.png"), 56, 87, width=560, height=315,
                  preserveAspectRatio=True, anchor="w")
    text(644, 349, "Operations", 24, accent, True)
    text(644, 315, "Find the Ashburn shortfall", 19)
    text(644, 289, "and the replacement host.", 19)
    text(644, 224, "Billing", 24, accent, True)
    text(644, 190, "Find both payer shares", 19)
    text(644, 164, "and the reconciliation list.", 19)
    pdf.showPage()

    title("What we checked")
    for y, heading, detail in [
        (337, "Database restore", "All nine query results matched the original build."),
        (248, "Outage recovery", "The shortfall cleared when the replacement allocation began."),
        (159, "Invoice issuance", "SQLite blocked issuance while a posted charge was underallocated."),
    ]:
        text(56, y, heading, 23, accent, True)
        text(56, y - 36, detail, 21)
    url = "https://github.com/kechavious/CloudNine_Systems"
    text(56, 54, url, 17, muted)
    pdf.linkURL(url, (56, 49, 460, 70), relative=0)
    pdf.showPage()
    pdf.save()


def report():
    styles = getSampleStyleSheet()
    source = (ROOT / "docs/final/Group4_Final_Analysis.md").read_text()
    flow = []
    for line in source.splitlines():
        if line.startswith("# "):
            flow.append(Paragraph(escape(line[2:]), styles["Title"]))
        elif line.startswith("## "):
            flow.append(Paragraph(escape(line[3:]), styles["Heading2"]))
        elif line:
            flow.extend([Paragraph(escape(line), styles["BodyText"]), Spacer(1, 7)])
    def footer(pdf, doc):
        pdf.setFont("Helvetica", 9)
        pdf.drawString(72, 34, "CloudNine Systems  /  Group 4  /  Final analysis")
        pdf.drawRightString(doc.pagesize[0]-72, 34, str(doc.page))
    SimpleDocTemplate(str(OUT / "Group4_Final_Analysis.pdf"), title="Group 4 Final Analysis",
                      invariant=1).build(flow, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    slides()
    report()
    subprocess.run([sys.executable, str(ROOT / "scripts/build_milestone1.py"), "--final"], check=True)
