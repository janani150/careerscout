from app.modules.resume_parser.skill_extractor import extract_skills
from app.modules.resume_parser.text_cleaner import clean_text


cleaned_description = clean_text(job_description)

required_skills = extract_skills(cleaned_description)

print(required_skills)
