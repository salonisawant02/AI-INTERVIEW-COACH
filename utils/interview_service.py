import re

from utils.question_generator import generate_questions


def get_questions(resume_text):

    raw_questions = generate_questions(resume_text)

    questions = []

    for line in raw_questions.split("\n"):

        line = line.strip()

        if not line:
            continue

        line = re.sub(r'^\d+\.\s*', '', line)

        if len(line) > 5:
            questions.append(line)

    return questions[:10]