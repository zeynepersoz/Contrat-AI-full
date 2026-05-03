import requests
import io
import docx

doc = docx.Document()
doc.add_paragraph("Müşteri, işbu sözleşme kapsamında doğabilecek tüm zararlar dahil olmak üzere sınırsız ve limitsiz sorumluluğu kabul eder. Ayrıca sözleşme tek taraflı fesih edilebilir ve fahiş gecikme cezası içerir.")
docx_io = io.BytesIO()
doc.save(docx_io)
docx_bytes = docx_io.getvalue()

print("Testing DOCX...")
res1 = requests.post("http://localhost:8000/analyze-contract", files={"file": ("test.docx", docx_bytes, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")})
print("DOCX Status:", res1.status_code)
if res1.status_code == 200:
    data = res1.json()
    for c in data['clauses']:
        print("Clause Type:", c.get('clause_type'))
        print("Risk Score:", c['ml_risk_score'])
        print("Risk Level:", c['ml_risk_level'])
        print("Violations:")
        for r in c['rule_results']:
            print(" -", r['rule_id'], ":", r['message'])
    print("Executive Summary:", data['summary'].get('executive_summary'))
else:
    print(res1.text)
