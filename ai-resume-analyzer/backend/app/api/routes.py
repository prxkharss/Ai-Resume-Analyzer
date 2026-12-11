from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from app.services.resume_parser import extract_text
from app.services.analyzer import analyze_resume

router = APIRouter()

@router.post("/analyze", summary="Analyze a resume against a job description")
async def analyze(resume: UploadFile = File(...), job_description: str = Form(..., min_length=20)):
    filename = (resume.filename or "").lower()
    if not filename.endswith((".pdf", ".docx")):
        raise HTTPException(415, "Unsupported file type. Upload a PDF or DOCX.")
    content = await resume.read()
    if not content:
        raise HTTPException(400, "The uploaded file is empty.")
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(413, "File exceeds the 5 MB limit.")
    try:
        text = extract_text(filename, content)
    except Exception as exc:
        raise HTTPException(400, "Could not read this document. Check that it is a valid, text-based PDF or DOCX.") from exc
    if len(text.strip()) < 80:
        raise HTTPException(400, "Not enough text extracted. Scanned/image-only PDFs are not supported yet.")
    return analyze_resume(text, job_description)
