from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from datetime import datetime


def generate_report(
    candidate_name,
    candidate_email,
    target_role,
    resume_file,
    stats,
    result,
    filename="AI_Interview_Report.pdf"
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    # ------------------------------------
    # Title
    # ------------------------------------

    elements.append(
        Paragraph(
            "<b><font size=22>AI Interview Coach</font></b>",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            "<b>Interview Assessment Report</b>",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1,20))

    # ------------------------------------
    # Candidate Information
    # ------------------------------------

    elements.append(
        Paragraph("<b>Candidate Information</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            f"<b>Name :</b> {candidate_name}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Email :</b> {candidate_email}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Target Role :</b> {target_role}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Resume :</b> {resume_file}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Date :</b> {datetime.now().strftime('%d-%m-%Y')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1,20))
    
    # ------------------------------------
    # Resume Statistics
    # ------------------------------------

    elements.append(
        Paragraph("<b>Resume Statistics</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(f"<b>Pages :</b> {stats['Pages']}", styles["Normal"])
    )

    elements.append(
        Paragraph(f"<b>Words :</b> {stats['Words']}", styles["Normal"])
    )

    elements.append(
        Paragraph(f"<b>Characters :</b> {stats['Characters']}", styles["Normal"])
    )

    elements.append(
        Paragraph(f"<b>Lines :</b> {stats['Lines']}", styles["Normal"])
    )

    elements.append(Spacer(1,20))

    # ------------------------------------
    # Interview Scores
    # ------------------------------------

    elements.append(
        Paragraph("<b>Interview Performance</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            f"<b>Overall Score :</b> {result['overall_score']}%",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Technical Score :</b> {result['technical_score']}%",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Communication Score :</b> {result['communication_score']}%",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Confidence Score :</b> {result['confidence_score']}%",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1,20))
    
    # ------------------------------------
    # Strengths
    # ------------------------------------

    elements.append(
        Paragraph("<b>Strengths</b>", styles["Heading2"])
    )

    for item in result["strengths"]:
        elements.append(
            Paragraph(f"• {item}", styles["Normal"])
        )

    elements.append(Spacer(1, 15))

    # ------------------------------------
    # Weaknesses
    # ------------------------------------

    elements.append(
        Paragraph("<b>Weaknesses</b>", styles["Heading2"])
    )

    for item in result["weaknesses"]:
        elements.append(
            Paragraph(f"• {item}", styles["Normal"])
        )

    elements.append(Spacer(1, 15))

    # ------------------------------------
    # Recommendations
    # ------------------------------------

    elements.append(
        Paragraph("<b>AI Recommendations</b>", styles["Heading2"])
    )

    for item in result["recommendations"]:
        elements.append(
            Paragraph(f"• {item}", styles["Normal"])
        )

    elements.append(Spacer(1, 20))

    # ------------------------------------
    # Final Verdict
    # ------------------------------------

    score = result["overall_score"]

    if score >= 85:
        verdict = "Excellent - Ready for Entry-Level Interviews"
    elif score >= 70:
        verdict = "Good - Continue Practicing"
    else:
        verdict = "Needs Improvement"

    elements.append(
        Paragraph("<b>Final Verdict</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(verdict, styles["Normal"])
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "<font size=9 color='grey'>Generated by AI Interview Coach</font>",
            styles["Normal"]
        )
    )

    doc.build(elements)

    return filename