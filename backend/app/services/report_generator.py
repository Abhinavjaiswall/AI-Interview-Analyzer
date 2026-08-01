from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph
import os

REPORT_FOLDER = "reports"

os.makedirs(REPORT_FOLDER, exist_ok=True)


def generate_report(session):

    report_path = os.path.join(
        REPORT_FOLDER,
        "interview_report.pdf"
    )

    doc = SimpleDocTemplate(report_path)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("<b>AI Interview Report</b>", styles["Title"])
    )

    story.append(Paragraph("<br/><br/>", styles["Normal"]))

    total = 0

    for i in range(len(session["answers"])):

        story.append(
            Paragraph(
                f"<b>Question {i+1}</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                session["questions"][i],
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                "<b>Answer:</b>",
                styles["Heading3"]
            )
        )

        story.append(
            Paragraph(
                session["answers"][i],
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Score:</b> {session['scores'][i]}/10",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph("<br/>", styles["Normal"])
        )

        total += session["scores"][i]

    overall = round(total / len(session["scores"]), 2)

    story.append(
        Paragraph(
            f"<b>Overall Score:</b> {overall}/10",
            styles["Heading1"]
        )
    )

    doc.build(story)

    return report_path