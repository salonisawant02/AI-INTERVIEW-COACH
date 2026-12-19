import fitz
import os
import re


UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def save_resume(uploaded_file):
    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path


def extract_resume_text(file_path):
    document = fitz.open(file_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text


def resume_statistics(text, file_path):

    document = fitz.open(file_path)

    stats = {
        "Pages": len(document),
        "Words": len(text.split()),
        "Characters": len(text),
        "Lines": len(text.split("\n"))
    }

    document.close()

    return stats
# ------------------------------------------
# Extract Candidate Name
# ------------------------------------------

def extract_candidate_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line) < 3:
            continue

        if "@" in line:
            continue

        if "phone" in line.lower():
            continue

        if "email" in line.lower():
            continue

        if "linkedin" in line.lower():
            continue

        if "github" in line.lower():
            continue

        # Ignore headings
        ignore = [
            "summary",
            "skills",
            "projects",
            "education",
            "certification",
            "experience",
            "hobbies"
        ]

        if line.lower() in ignore:
            continue

        # Return first alphabetic line
        if all(ch.isalpha() or ch.isspace() for ch in line):
            return line

    return "Not Found"


# ------------------------------------------
# Extract Email
# ------------------------------------------

def extract_email(text):

    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if match:
        return match.group()

    return "Not Found"


# ------------------------------------------
# Extract Phone Number
# ------------------------------------------

def extract_phone(text):

    match = re.search(
        r"(\+91[\s-]?\d{10}|\d{10})",
        text
    )

    if match:
        return match.group()

    return "Not Found"
print("resume_parser loaded successfully - resume_parser.py:130")