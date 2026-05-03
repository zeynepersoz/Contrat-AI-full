import io
import docx
from ai.main import extract_text_from_file

doc = docx.Document()
doc.add_paragraph('sınırsız ve limitsiz sorumluluk tek taraflı fesih')
docx_io = io.BytesIO()
doc.save(docx_io)
docx_bytes = docx_io.getvalue()

text = extract_text_from_file("test.docx", docx_bytes)
print("EXTRACTED TEXT:", text)
