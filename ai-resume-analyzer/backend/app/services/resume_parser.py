from io import BytesIO
from pypdf import PdfReader
from docx import Document

def extract_text(filename, data):
    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(data))
        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")
        return "\\n".join(page.extract_text() or "" for page in reader.pages)
    if filename.endswith(".docx"):
        doc = Document(BytesIO(data))
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.append(" | ".join(cell.text for cell in row.cells))
        return "\\n".join(parts)
    raise ValueError("Only PDF and DOCX files are supported.")
