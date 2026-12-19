import re

SKILLS = [
    "python",
    "sql",
    "excel",
    "power bi",
    "tableau",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "docker",
    "aws",
    "azure",
    "spark",
    "hadoop",
    "git",
    "github",
    "html",
    "css",
    "javascript",
    "flask",
    "streamlit",
    "statistics",
    "data visualization",
    "nlp",
    "computer vision"
]


def extract_skills(text):

    text = text.lower()

    found = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):

            found.append(skill)

    return sorted(list(set(found)))


def compare_resume_with_jd(resume_text, jd_text):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    matched = [
        skill for skill in jd_skills
        if skill in resume_skills
    ]

    missing = [
        skill for skill in jd_skills
        if skill not in resume_skills
    ]

    if len(jd_skills) == 0:
        score = 0
    else:
        score = round(
            len(matched) / len(jd_skills) * 100
        )

    return {
        "score": score,
        "matched": matched,
        "missing": missing
    }