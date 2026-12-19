import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# ==========================================
# DEVELOPMENT MODE
# ==========================================

DEVELOPMENT = True

# ==========================================
# GEMINI
# ==========================================

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


def evaluate_interview(questions, answers):

    # ==========================================
    # DEVELOPMENT MODE
    # ==========================================

    if DEVELOPMENT:

        total_questions = len(answers)

        technical_total = 0
        communication_total = 0
        confidence_total = 0

        strengths = []
        weaknesses = []
        recommendations = []

        for answer in answers:

            words = len(answer.strip().split())

            if words == 0:

                tech = 0
                comm = 0
                conf = 0

                weaknesses.append(
                    "One or more questions were left unanswered."
                )

                recommendations.append(
                    "Answer every interview question."
                )

            elif words <= 3:

                tech = 2
                comm = 3
                conf = 2

                weaknesses.append(
                    "Answers are too short."
                )

                recommendations.append(
                    "Explain answers with more detail."
                )

            elif words <= 10:

                tech = 4
                comm = 5
                conf = 5

                strengths.append(
                    "Basic understanding shown."
                )

                recommendations.append(
                    "Support answers with examples."
                )

            elif words <= 25:

                tech = 6
                comm = 7
                conf = 7

                strengths.append(
                    "Good explanation."
                )

            elif words <= 50:

                tech = 8
                comm = 8
                conf = 8

                strengths.append(
                    "Detailed technical answer."
                )

            else:

                tech = 10
                comm = 10
                conf = 10

                strengths.append(
                    "Excellent interview answer."
                )

            technical_total += tech
            communication_total += comm
            confidence_total += conf

        technical_score = round(
            technical_total / total_questions * 10
        )

        communication_score = round(
            communication_total / total_questions * 10
        )

        confidence_score = round(
            confidence_total / total_questions * 10
        )

        overall_score = round(
            (
                technical_score +
                communication_score +
                confidence_score
            ) / 3
        )

        return {

            "overall_score": overall_score,

            "technical_score": technical_score,

            "communication_score": communication_score,

            "confidence_score": confidence_score,

            "strengths": list(set(strengths)),

            "weaknesses": list(set(weaknesses)),

            "recommendations": list(set(recommendations))
        }

    # ==========================================
    # GEMINI MODE
    # ==========================================

    qa = ""

    for i in range(len(questions)):

        qa += f"""

Question {i+1}
{questions[i]}

Answer
{answers[i]}

"""

    prompt = f"""
You are a Senior Technical Interviewer.

Evaluate the interview professionally.

Return ONLY valid JSON.

{{
"overall_score":0,
"technical_score":0,
"communication_score":0,
"confidence_score":0,
"strengths":[],
"weaknesses":[],
"recommendations":[]
}}

Interview

{qa}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    text = text.replace("```json", "")
    text = text.replace("```", "")

    try:

        return json.loads(text)

    except Exception:

        return {

            "overall_score": 0,

            "technical_score": 0,

            "communication_score": 0,

            "confidence_score": 0,

            "strengths": [],

            "weaknesses": [],

            "recommendations": []
        }