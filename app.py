from fastapi import FastAPI, UploadFile
from parser import ResumeParser
import shutil

app = FastAPI()
parser = ResumeParser()

@app.post("/parse_resume")
async def parse_resume(file: UploadFile):
    file_path = file.filename
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    result = parser.parse_file(file_path)
    return result
