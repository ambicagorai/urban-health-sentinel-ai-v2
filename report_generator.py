from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def generate_report(aqi, temp, humidity, risk, score, explanation, action):
    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("<b>Urban Health Sentinel AI Report</b>", styles["Title"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"Generated on: {datetime.now()}", styles["Normal"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph("<b>Inputs:</b>", styles["Heading2"]))
    content.append(Paragraph(f"AQI: {aqi}", styles["Normal"]))
    content.append(Paragraph(f"Temperature: {temp}", styles["Normal"]))
    content.append(Paragraph(f"Humidity: {humidity}", styles["Normal"]))

    content.append(Spacer(1, 10))

    content.append(Paragraph(f"<b>Risk Level:</b> {risk}", styles["Normal"]))
    content.append(Paragraph(f"<b>Risk Score:</b> {score}", styles["Normal"]))

    content.append(Spacer(1, 10))

    content.append(Paragraph(f"<b>AI Explanation:</b> {explanation}", styles["Normal"]))
    content.append(Paragraph(f"<b>Recommended Action:</b> {action}", styles["Normal"]))

    doc.build(content)

    return "report.pdf"