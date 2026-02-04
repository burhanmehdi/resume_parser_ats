import re
import json
import spacy
from pdfminer.high_level import extract_text
from docx import Document

nlp = spacy.load("en_core_web_sm")

class ResumeParser:

    def __init__(self, skills_file="skills.json"):
        with open(skills_file, "r") as f:
            self.skills_db = json.load(f)["skills"]

    def read_file(self, file_path):
        if file_path.endswith(".pdf"):
            return extract_text(file_path)
        elif file_path.endswith(".docx"):
            doc = Document(file_path)
            return "\n".join([p.text for p in doc.paragraphs])
        else:
            raise ValueError("Unsupported file format")

    def clean_text(self, text):
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def extract_contact(self, text):
        email = re.findall(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', text)
        phone = re.findall(r'\b\d{10}\b', text)
        linkedin = re.findall(r'(https?://www\.linkedin\.com/\S+)', text)

        return {
            "email": email[0] if email else None,
            "phone": phone[0] if phone else None,
            "linkedin": linkedin[0] if linkedin else None
        }

    def extract_name(self, text):
        doc = nlp(text[:300])
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                return ent.text
        return None

    def extract_skills(self, text):
        text_lower = text.lower()
        found_skills = []
        for skill in self.skills_db:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        return list(set(found_skills))

    def parse_file(self, file_path):
        raw_text = self.read_file(file_path)
        clean_text = self.clean_text(raw_text)

        return {
            "name": self.extract_name(clean_text),
            "contact": self.extract_contact(clean_text),
            "skills": self.extract_skills(clean_text)
        }
