import asyncio
from ai.ai.extraction.clause_extractor import extract_clauses

text = """SÖZLEŞME (KEYWORD OPTIMIZED – TEST İÇİN)
Madde 1 – Sorumluluk
Müşteri, işbu sözleşme kapsamında doğabilecek tüm zararlar, her türlü zarar, doğrudan
ve dolaylı zararlar dahil olmak üzere sınırsız ve limitsiz sorumluluğu kabul eder.
Taraflar, bu sorumluluğun müteselsilen uygulanacağını kabul eder.
Madde 2 – Tek Taraflı Fesih ve Değişiklik
Hizmet Sağlayıcı, sözleşmeyi tek taraflı fesih hakkına sahiptir.
Sözleşme, derhal fesih, önceden bildirmeksizin, sebep göstermeksizin ve dilediği
zaman sona erdirilebilir.
Hizmet Sağlayıcı sözleşme şartlarını tek taraflı olarak değiştir hakkına sahiptir."""

async def main():
    res = await extract_clauses(text, provider="groq")
    for i, c in enumerate(res.clauses):
        print(f"Clause {i+1} text from Groq:")
        print(repr(c.text))
        print("Violations found by Groq:")
        print(c.violations)

if __name__ == "__main__":
    asyncio.run(main())
