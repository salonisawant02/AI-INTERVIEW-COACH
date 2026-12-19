import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Get API Key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Configure Gemini
genai.configure(api_key=API_KEY)

# Latest Gemini Flash Model
model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text):

    prompt = f"""
You are a professional HR recruiter and technical interviewer.

Analyze the following resume.

Resume:
{resume_text}

Return the response in proper Markdown with these headings.

# Professional Summary

# Technical Skills

# Soft Skills

# Strengths

# Weaknesses

# Missing Skills

# Recommended Job Roles

# Resume Score (out of 100)

# Suggestions for Improvement
"""

    response = model.generate_content(prompt)

    return response.text