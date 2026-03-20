import re

SKILLS_LIST = [
    "Python", "Java", "C", "SQL", "React", "JavaScript", "HTML", "CSS",
    "MongoDB", "MySQL", "FastAPI", "Flask", "Django", "Spring Boot",
    "REST APIs", "Git", "GitHub", "AWS", "Postman"
]

def extract_email(text: str):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0) if match else None

def extract_phone(text: str):
    match = re.search(r'(\+91[-\s]?)?[6-9]\d{9}', text)
    return match.group(0) if match else None

def extract_name(text: str):
    lines = text.strip().split("\n")
    for line in lines[:5]:
        if len(line.split()) >= 2 and len(line) < 50:
            return line.strip()
    return None

def extract_skills(text: str):
    found_skills = []
    lower_text = text.lower()
    for skill in SKILLS_LIST:
        if skill.lower() in lower_text:
            found_skills.append(skill)
    return list(set(found_skills))

def parse_resume(text: str):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text)
    }