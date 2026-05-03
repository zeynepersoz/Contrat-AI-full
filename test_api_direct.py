import requests

text = """SÖZLEŞME (KEYWORD OPTIMIZED – TEST İÇİN)
Madde 1 – Sorumluluk
Müşteri, işbu sözleşme kapsamında doğabilecek tüm zararlar, her türlü zarar, doğrudan
ve dolaylı zararlar dahil olmak üzere sınırsız ve limitsiz sorumluluğu kabul eder.
Taraflar, bu sorumluluğun müteselsilen uygulanacağını kabul eder.
"""

res = requests.post("http://localhost:8000/api/v1/analyze", json={
    "id": 1,
    "name": "test.txt",
    "text": text,
    "provider": "groq"
})
print("Status:", res.status_code)
print(res.json())
