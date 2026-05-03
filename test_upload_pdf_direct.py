import requests
file_path = "/Users/zeynepersoz/Downloads/keyword_optimized_sozlesme.pdf"
with open(file_path, "rb") as f:
    pdf_bytes = f.read()

res = requests.post(
    "http://localhost:8000/analyze-contract", 
    files={"file": ("keyword_optimized_sozlesme.pdf", pdf_bytes, "application/pdf")}
)
print("Status:", res.status_code)
data = res.json()
print("clause_count:", data.get('clause_count'))
print("clauses:", len(data.get('clauses', [])))
if not data.get('clauses'):
    print("Summary error:", data.get('summary', {}).get('error'))
