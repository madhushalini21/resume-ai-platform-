import re

SKILL_KEYWORDS = [
    "python", "java", "c++", "sql", "machine learning", "deep learning",
    "data science", "aws", "excel", "communication", "html", "css",
    "javascript", "react", "git", "flask", "django", "data analysis"
]

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_skills(text):
    text = clean_text(text)
    found = []

    for skill in SKILL_KEYWORDS:
        if re.search(rf'\b{re.escape(skill)}\b', text):
            found.append(skill)

    return list(set(found))
