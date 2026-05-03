import asyncio
import io
from ai.ai.extraction.clause_extractor import extract_clauses
from ai.main import extract_text_from_file

async def main():
    file_path = "/Users/zeynepersoz/Downloads/keyword_optimized_sozlesme.pdf"
    with open(file_path, "rb") as f:
        pdf_bytes = f.read()
    
    text = extract_text_from_file("keyword_optimized_sozlesme.pdf", pdf_bytes)
    print("Extracted Text Length:", len(text))
    print("Extracted Text:")
    print(repr(text[:200]))
    
    try:
        res = await extract_clauses(text, provider="groq")
        print("Clauses extracted by Groq:", len(res.clauses))
        if len(res.clauses) == 0:
            print("Summary:", res.summary)
    except Exception as e:
        print("Crash:", str(e))

if __name__ == "__main__":
    asyncio.run(main())
