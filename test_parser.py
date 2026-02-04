from parser import ResumeParser
import json

parser = ResumeParser()
result = parser.parse_file("Burhan_Mehdi_ATS_Resume.pdf")

print(json.dumps(result, indent=4))
