# AI Resume Analyzer

A full-stack resume analysis app built with **React + Vite**, **FastAPI**, and **NLP**. Upload a PDF/DOCX resume, paste a job description, and review skill overlap, missing skills, section detection, text similarity, and actionable suggestions.

## Features
- PDF and DOCX text extraction
- Skill extraction and job-skill overlap
- TF-IDF cosine-similarity job match indicator
- ATS-style keyword coverage indicator
- Resume structure/quality heuristic
- Improvement suggestions
- Responsive React dashboard
- FastAPI REST API and Swagger docs
- Tests and GitHub Actions CI
- No paid API key required

> Scores are transparent learning heuristics, not results from a commercial ATS or predictions of hiring outcomes. Do not add skills or experience you do not have.

## Run on Windows (Python 3.10)

### Backend terminal
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API: http://127.0.0.1:8000/docs

### Frontend in a second terminal
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173.

If PowerShell blocks virtual-environment activation:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Test backend
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pytest -q
```

## API
`POST /api/analyze` accepts multipart fields `resume` (PDF/DOCX) and `job_description` (text). Maximum upload size is 5 MB. Scanned/image-only PDFs are not supported in this version.

## Privacy
The starter app processes the resume in the locally running backend and does not save uploaded resumes to a database. Avoid sending sensitive documents to servers you do not control.

## Repository structure
```text
backend/       FastAPI API, parser, NLP analysis, tests
frontend/      React/Vite user interface
.github/       GitHub Actions CI
README.md      Project documentation
UPLOAD_TO_GITHUB.md  Upload steps
```

See [UPLOAD_TO_GITHUB.md](UPLOAD_TO_GITHUB.md) for publishing this project.
