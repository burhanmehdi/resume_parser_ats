# ATS Resume Parser using NLP

## Project Overview

Recruitment processes often face challenges due to the large volume of resumes received for a single job opening. Manual screening is time-consuming and inefficient. This project implements a basic Applicant Tracking System (ATS) Resume Parser that automatically reads resumes, extracts key information, and converts it into structured JSON format.

The system supports PDF and DOCX resumes, applies Natural Language Processing (NLP) techniques and Regular Expressions, and exposes the functionality through a FastAPI web service.

This project is suitable for:
- Final-year engineering projects
- NLP / Data Science internships
- Backend + NLP demonstrations

---

## Features

- Supports PDF and DOCX resume formats
- Cleans and normalizes extracted text
- Extracts candidate name using spaCy NER
- Extracts email, phone number, and LinkedIn profile using Regex
- Extracts skills using a predefined skill knowledge base
- Outputs structured JSON data
- REST API built using FastAPI
- Interactive API testing using Swagger UI

---

## Project Architecture

Resume File (PDF/DOCX)
→ Text Extraction  
→ Text Cleaning  
→ NLP & Regex Processing  
→ Skill Matching  
→ Structured JSON Output  
→ API Response  

---

## Project Structure

resume_parser_ats/
│
├── app.py              # FastAPI application
├── parser.py           # Resume parsing engine
├── skills.json         # Skill knowledge base
├── requirements.txt    # Project dependencies
├── sample_resume.pdf   # Sample resume for testing
└── README.md           # Project documentation

---

## Technologies Used

Programming Language:
- Python 3.8+

Libraries and Frameworks:
- spaCy (Named Entity Recognition)
- pdfminer.six (PDF text extraction)
- python-docx (DOCX text extraction)
- FastAPI (REST API)
- Uvicorn (ASGI server)
- Regular Expressions (Regex)

---

## Installation and Setup

### Step 1: Open Project Folder
Open the project folder in VS Code.

### Step 2: Install Dependencies
Run the following command in the VS Code terminal:

pip install -r requirements.txt

### Step 3: Download spaCy Language Model

python -m spacy download en_core_web_sm

---

## Running the Application

### Option 1: Run Resume Parser Directly

Create a test file (optional):

from parser import ResumeParser
import json

parser = ResumeParser()
result = parser.parse_file("sample_resume.pdf")
print(json.dumps(result, indent=4))

Run:

python test_parser.py

---

### Option 2: Run FastAPI Server

Start the API server:

python -m uvicorn app:app --reload

If successful, you will see:

Uvicorn running on http://127.0.0.1:8000

---

## Using the API

1. Open browser and go to:
   http://127.0.0.1:8000/docs
2. Select POST /parse_resume
3. Click "Try it out"
4. Upload a PDF or DOCX resume
5. Click "Execute"

---

## Sample Output

{
  "name": null,
  "contact": {
    "email": "s.m.burhanxmehdi@gmail.com",
    "phone": "9866571325",
    "linkedin": null
  },
  "skills": [
    "data science",
    "git",
    "pandas",
    "java",
    "python",
    "sql",
    "numpy",
    "machine learning",
    "flask",
    "nlp"
  ]
}

---

## Skill Knowledge Base

Skills are stored in the skills.json file and matched using keyword-based search.

Features:
- Case-insensitive matching
- Easy to extend by adding new skills
- Handles basic skill variations

---

## Future Enhancements

- Education and Experience extraction
- Resume ranking against job descriptions
- Skill proficiency scoring
- Frontend user interface
- Advanced transformer-based NLP models
- Database integration

---

## Learning Outcomes

- Understanding unstructured text processing
- Applying NLP techniques to real-world resumes
- Using Regex for information extraction
- Building REST APIs with FastAPI
- Structuring data for ATS systems

---

## Author

Your Name  
Final-Year Engineering Student  
Specialization: AI / ML / Data Science
