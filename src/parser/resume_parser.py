import pdfplumber
import re


def read_resume(file_path):
    """
    Read text from PDF resume.
    """

    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    # Fix common PDF extraction spacing issues
    text = text.replace(" @", "@")
    text = text.replace("@ ", "@")
    text = text.replace(" .", ".")
    text = text.replace(". ", ".")

    return text


def extract_resume_details(text):
    """
    Extract important fields from resume text.
    """

    data = {}

    # ----------------------------
    # Name
    # ----------------------------
    lines = text.split("\n")

    if lines:
        data["full_name"] = lines[0].strip()

    # ----------------------------
    # Email
    # ----------------------------
    email = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if email:
        data["email"] = email.group()

    # ----------------------------
    # Phone
    # ----------------------------
    phone = re.search(
        r"(\+91\s?)?[6-9]\d{9}",
        text
    )

    if phone:
        data["phone"] = phone.group()

    # ----------------------------
    # LinkedIn
    # ----------------------------
    linkedin = re.search(
        r"linkedin\.com/[^\s]+",
        text
    )

    if linkedin:
        data["linkedin"] = linkedin.group()

    # ----------------------------
    # GitHub
    # ----------------------------
    github = re.search(
        r"github\.com/[^\s]+",
        text
    )

    if github:
        data["github"] = github.group()

    # ----------------------------
    # Portfolio
    # ----------------------------
    portfolio = re.search(
        r"[A-Za-z0-9.-]+\.netlify\.app/?",
        text
    )

    if portfolio:
        data["portfolio"] = portfolio.group()

    # ----------------------------
    # Skills
    # ----------------------------

    skill_list = [
        "Python",
        "SQL",
        "Java",
        "JavaScript",
        "HTML",
        "CSS",
        "PHP",
        "MySQL",
        "GitHub",
        "VS Code",
        "Jupyter Notebook",
        "Machine Learning",
        "Data Science"
    ]

    skills_found = []

    lower_text = text.lower()

    for skill in skill_list:
        if skill.lower() in lower_text:
            skills_found.append(skill)

    data["skills"] = skills_found

    return data


if __name__ == "__main__":

    file_path = "input/M CHANNAVEERESHA.pdf"

    text = read_resume(file_path)

    details = extract_resume_details(text)

    print("\n========== Resume Details ==========\n")

    for key, value in details.items():
        print(f"{key}: {value}")