import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# ==========================================
# DEVELOPMENT MODE
# ==========================================

DEVELOPMENT = False

# ==========================================
# GEMINI
# ==========================================

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_questions(resume_text):

    # --------------------------------------
    # Development Mode
    # --------------------------------------

    if DEVELOPMENT:

        return """
1. Tell me about yourself.

2. Explain one of your projects.

3. What are your strengths?

4. Explain Python Lists and Tuples.

5. What is SQL?

6. What is Machine Learning?

7. Explain Pandas.

8. Why should we hire you?

9. What challenges did you face in your project?

10. Where do you see yourself in 5 years?
"""

    # --------------------------------------
    # Production Mode
    # --------------------------------------

    prompt = f"""
You are a Senior Technical Interviewer.

Carefully read the candidate's resume below.

Generate EXACTLY 10 interview questions.

Instructions:

- Questions MUST be based on the candidate's resume.
- Ask about projects mentioned.
- Ask about technical skills listed.
- Ask about internships or work experience if available.
- Ask about tools and technologies used.
- Ask about certifications if present.
- Include ONLY 2 behavioural/HR questions.
- Do NOT ask about technologies that are NOT mentioned.
- Make the interview unique for this resume.
- Avoid repeating common interview questions across different resumes.

Resume:

{resume_text}

Return ONLY a numbered list of 10 questions.
"""

    response = model.generate_content(prompt)

    return response.text