from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(patient):

    filename = f"Patient_{patient[1]}.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    # Title
    story.append(
        Paragraph("<b>SmileCare Dental Clinic</b>", styles["Title"])
    )

    story.append(
        Paragraph("Dental Implant Consultation Report", styles["Heading2"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # Patient Details
    story.append(
        Paragraph(f"<b>Patient Name:</b> {patient[1]}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Age:</b> {patient[2]}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Smoking:</b> {patient[3]}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Diabetes:</b> {patient[4]}", styles["Normal"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph(
            "<b>Eligibility:</b> Suitable for Dental Implant Consultation",
            styles["Normal"]
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph(
            "Thank you for choosing SmileCare Dental Clinic.",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            "This report is computer generated.",
            styles["Normal"]
        )
    )

    doc.build(story)

    return filename