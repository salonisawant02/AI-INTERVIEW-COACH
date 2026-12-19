import streamlit as st
import google.generativeai as genai
import os

from dotenv import load_dotenv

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


def analyze_resume(resume_text):

    # --------------------------------------
    # DEVELOPMENT MODE
    # --------------------------------------

    if DEVELOPMENT:

        return f"""
# ATS Resume Analysis

## ATS Score
**91 / 100**

---

## Predicted Role
**Data Scientist**

---

## Technical Skills

- Python
- SQL
- Machine Learning
- Pandas
- NumPy
- Power BI
- Tableau
- Data Visualization

---

## Soft Skills

- Communication
- Teamwork
- Leadership
- Problem Solving
- Critical Thinking

---

## Strengths

- Strong Python fundamentals
- Good Machine Learning knowledge
- Good project experience
- Good SQL knowledge
- Strong analytical skills

---

## Weaknesses

- Cloud Computing
- Docker
- System Design
- Advanced Deep Learning

---

## Missing Skills

- AWS
- Azure
- Docker
- Kubernetes
- Apache Spark

---

## Suggestions

- Learn Cloud Computing
- Practice DSA
- Build more end-to-end projects
- Improve SQL interview preparation
- Contribute to GitHub regularly
"""

    # --------------------------------------
    # PRODUCTION MODE
    # --------------------------------------

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the following resume.

Provide:

1. ATS Score (Out of 100)

2. Predicted Role

3. Technical Skills

4. Soft Skills

5. Strengths

6. Weaknesses

7. Missing Skills

8. Suggestions

Resume:

{resume_text}
"""

    response = model.generate_content(prompt)

    return response.text


def show_analysis():

    st.title("AI Resume Analysis")

    st.divider()

    if "resume_text" not in st.session_state or not st.session_state.resume_text:
        st.warning("Please upload a resume first.")
        return

    if st.button("Generate AI Analysis", use_container_width=True):

        with st.spinner("Analyzing Resume..."):

            analysis = analyze_resume(
                st.session_state.resume_text
            )

            st.session_state.analysis = analysis

    if "analysis" in st.session_state and st.session_state.analysis:

        st.success("Analysis Completed")

        st.divider()

        st.markdown(st.session_state.analysis)