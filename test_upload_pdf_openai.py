import asyncio
import os
from ai.ai.extraction.clause_extractor import extract_clauses
from ai.main import extract_text_from_file

async def main():
    file_path = "/Users/zeynepersoz/Downloads/prof-services-agrmt (1).pdf"
    with open(file_path, "rb") as f:
        pdf_bytes = f.read()
    
    text = extract_text_from_file("prof-services-agrmt.pdf", pdf_bytes)
    print("Extracted Text Length:", len(text))
    
    try:
        res = await extract_clauses(text, provider="openai")
        print("Clauses extracted by OpenAI:", len(res.clauses))
    except Exception as e:
        print("Crash:", str(e))

if __name__ == "__main__":
    asyncio.run(main())
