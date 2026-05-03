import requests

file_path = "/Users/zeynepersoz/Downloads/prof-services-agrmt (1).pdf"
with open(file_path, "rb") as f:
    pdf_bytes = f.read()

res = requests.post(
    "http://localhost:8000/analyze-contract", 
    files={"file": ("prof-services-agrmt.pdf", pdf_bytes, "application/pdf")}
)
print("Response:", res.text)
