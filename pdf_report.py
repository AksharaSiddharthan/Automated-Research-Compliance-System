from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def create_pdf_report(filename, parsed, report, output_path):
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    y = height - 50
    c.drawString(50, y, f"Standard: {report['standard']}")
    y -= 15

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "IEEE Compliance Analysis Report")

    y -= 30
    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Document: {filename}")
    y -= 15
    c.drawString(50, y, f"Pages: {parsed['pages']}")
    y -= 15
    c.drawString(50, y, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

    y -= 30
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Compliance Scores")

    y -= 20
    c.setFont("Helvetica", 10)
    scores = report["breakdown"]
    c.drawString(60, y, f"Overall Score: {scores['overall']}%")
    y -= 15
    c.drawString(60, y, f"Formatting: {scores['formatting']}%")
    y -= 15
    c.drawString(60, y, f"Structure: {scores['structure']}%")
    y -= 15
    c.drawString(60, y, f"References: {scores['references']}%")

    y -= 30
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Detected Issues")

    y -= 20
    c.setFont("Helvetica", 10)

    if not report["issues"]:
        c.drawString(60, y, "No major compliance issues detected.")
    else:
        for issue in report["issues"]:
            c.drawString(60, y, f"- {issue}")
            y -= 14
            if y < 50:
                c.showPage()
                y = height - 50

    c.save()
