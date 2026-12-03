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
OUT = ROOT / "output/final"
OUT.mkdir(parents=True, exist_ok=True)


def slides():
    pdf = Canvas(str(OUT / "Group4_Final_Presentation.pdf"), pagesize=(960, 540), invariant=1)
    pdf.setTitle("Group 4 | CloudNine Systems | Final Presentation")
    navy = "#182542"
    ink = "#223556"
    muted = "#465975"
    accent = "#00675E"

    def text(x, y, content, size=18, color=ink, bold=False):
        pdf.setFillColor(colors.HexColor(color))
        pdf.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        pdf.drawString(x, y, content)
        assert pdf.stringWidth(content, "Helvetica-Bold" if bold else "Helvetica", size) <= 910 - x, content

    def page(number, section, title, subtitle):
        pdf.setFillColor(colors.HexColor("#F2F5FA"))
        pdf.rect(0, 0, 960, 540, fill=1, stroke=0)
        pdf.setFillColor(colors.HexColor(navy))
        pdf.rect(0, 370, 960, 170, fill=1, stroke=0)
        text(52, 495, section, 14, "#B3E4DC", True)
        text(52, 432, title, 41, "#FFFFFF", True)
        text(53, 396, subtitle, 17, "#E0E8F6")
        text(52, 29, "CLOUDNINE SYSTEMS  /  CSCI-UA 60  /  GROUP 4", 10, muted, True)
        text(870, 29, f"{number:02d} / 08", 10, muted)

    def card(x, y, width, heading, lines):
        pdf.setFillColor(colors.white)
        pdf.roundRect(x, y, width, 95, 9, fill=1, stroke=0)
        text(x + 17, y + 68, heading, 18, accent, True)
        for i, line in enumerate(lines):
            text(x + 17, y + 42 - i * 19, line, 15)

    page(1, "FINAL PROJECT PRESENTATION", "CloudNine Systems",
         "A database-backed dashboard for cloud operations and billing")
    text(53, 296, "From a resource request to an issued invoice", 27, ink, True)
    text(53, 248, "Gordon Chau  /  Lujun Lyu  /  Haochen Zhang  /  Yi Wang", 19, muted)
    for x, value, label in [(53, "20", "SQLite tables"), (340, "24,459", "synthetic rows"), (645, "9", "analytical queries")]:
        text(x, 139, value, 43, accent, True)
        text(x, 108, label, 17, muted)
    pdf.showPage()

    page(2, "SYSTEM MODEL", "Four connected domains",
         "Reservations, physical capacity, usage records and payer obligations")
    card(52, 237, 419, "Clients and reservations",
         ["Clients submit reservation items specifying", "resource type, quantity and location."])
    card(489, 237, 419, "Infrastructure",
         ["Regions contain zones and data centers.", "Resource states determine available capacity."])
    card(52, 118, 419, "Deployments and usage",
         ["Allocations connect items to resources.", "Provisioned services generate usage records."])
    card(489, 118, 419, "Services and billing",
         ["Rates price usage. Charge shares appear", "on payer invoices as line items."])
    text(52, 71, "See the final ERD for the connected model, keys and cardinalities.", 15, muted)
    pdf.showPage()

    page(3, "DATABASE DESIGN", "History stays queryable",
         "SQLite stores six months of synthetic activity, May–October 2026")
    for y, title, detail in [
        (301, "Derive location", "Resources store their data center. Joins recover the zone and region."),
        (236, "Preserve operational history", "UTC intervals record state and allocation changes. Supersession links track corrections."),
        (171, "Derive the payer", "Each charge share references an invoice, which identifies the billing account."),
        (106, "Protect issued invoices", "SQLite triggers check reconciliation at issuance and prevent later changes."),
    ]:
        text(53, y, title, 19, accent, True)
        text(53, y-25, detail, 16)
    pdf.showPage()

    page(4, "OPERATIONS  /  Q1–Q5", "Why location mattered",
         "Capacity snapshot at 12:00 UTC on September 10, 2026")
    for y, label, amount, bar in [(283, "Newark", 64, "#00675E"), (223, "Ashburn", 48, "#3D598B")]:
        text(52, y+7, label, 19, ink, True)
        pdf.setFillColor(colors.HexColor(bar))
        pdf.roundRect(180, y, amount*7, 30, 5, fill=1, stroke=0)
        text(194+amount*7, y+7, f"{amount} free vCPUs", 17)
    text(52, 147, "Atlas Labs required two eligible Ashburn compute assets. One was available.", 18, ink, True)
    text(52, 107, "CMP-04 replaced failed host CMP-01 at 00:00 UTC on September 11.", 16)
    text(52, 80, "The shortage query returned zero outstanding items at the recovery snapshot.", 16)
    pdf.showPage()

    page(5, "BILLING  /  Q6–Q8", "From usage to payer shares",
         "Atlas Labs compute usage after the September 11 meter correction")
    for x, value, label in [(52, "100", "Estimated vCPU-hours"), (341, "120", "Actual vCPU-hours"), (638, "$60.00", "Metered charge before credit")]:
        text(x, 278, value, 39, accent, True)
        text(x, 251, label, 16)
    text(52, 191, "Payer", 16, muted, True)
    text(581, 191, "Metered share", 16, muted, True)
    text(763, 191, "Credit share", 16, muted, True)
    for y, name, charge, credit in [(149, "Atlas Labs Billing", "$36.00", "−$3.60"),
                                    (107, "Northstar Research Foundation Billing", "$24.00", "−$2.40")]:
        pdf.setStrokeColor(colors.HexColor("#CDD9EB"))
        pdf.line(52, y+24, 908, y+24)
        text(52, y, name, 17)
        text(581, y, charge, 17)
        text(763, y, credit, 17)
    pdf.showPage()

    page(6, "BILLING  /  Q9", "Two charges need review",
         "Charge reconciliation before invoice issuance")
    card(52, 219, 418, "Charge 4816  /  Unallocated", ["Posted $68.00  •  Allocated $0.00", "Unallocated balance $68.00"])
    card(489, 219, 419, "Charge 4727  /  Underallocated", ["Posted $51.50  •  Allocated $50.50", "Unallocated balance $1.00"])
    text(52, 146, "Both discrepancies are synthetic test cases. Neither reached an issued invoice.", 17)
    text(52, 102, "The dashboard groups posted amounts by consuming client and invoice amounts by payer.", 16)
    pdf.showPage()

    page(7, "WEB DEMO", "Two views over the same data",
         "The Python server restores SQLite and executes the nine SQL queries")
    card(52, 237, 419, "Operations",
         ["Compare available capacity and downtime.", "Trace the Atlas Labs shortfall and replacement."])
    card(489, 237, 419, "Billing",
         ["Compare usage estimates, fees and credits.", "Trace payer shares and review open charges."])
    text(52, 166, "Start the demo", 20, accent, True)
    text(52, 128, "python3 app.py", 23, ink, True)
    text(52, 92, "Open http://127.0.0.1:8000 in a browser.", 16)
    pdf.showPage()

    page(8, "VALIDATION AND SCOPE", "What we verified",
         "Data restore, query results and the reservation-to-invoice example")
    for y, title, detail in [
        (300, "Database restore", "20 tables and 24,459 rows restored with zero integrity violations."),
        (236, "Scenario checks", "Outage recovery, interval clipping, usage corrections and invoice issuance."),
        (172, "Demonstration scope", "Read-only dashboard with fixed reporting dates and synthetic activity."),
    ]:
        text(52, y, title, 19, accent, True)
        text(52, y-25, detail, 16)
    url = "https://github.com/kechavious/CloudNine_Systems"
    text(52, 84, url, 16, accent, True)
    pdf.linkURL(url, (52, 80, 465, 102), relative=0)
    pdf.showPage()
    pdf.save()


def report():
    styles = getSampleStyleSheet()
    source = (ROOT / "docs/Group4_Final_Analysis.md").read_text()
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
