import requests
import sys

file_path = "/Users/zeynepersoz/Downloads/prof-services-agrmt (1).pdf"
try:
    with open(file_path, "rb") as f:
        pdf_bytes = f.read()
except FileNotFoundError:
    print(f"File not found: {file_path}")
    sys.exit(1)

print("Testing PDF Upload...")
res = requests.post(
    "http://localhost:8000/analyze-contract", 
    files={"file": ("prof-services-agrmt.pdf", pdf_bytes, "application/pdf")}
)
print("Status:", res.status_code)
if res.status_code == 200:
    data = res.json()
    print("Total Clauses:", len(data.get('clauses', [])))
else:
    print("Response:", res.text)
