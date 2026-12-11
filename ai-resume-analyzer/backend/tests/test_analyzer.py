from app.services.analyzer import analyze_resume, extract_skills
from fastapi.testclient import TestClient
from app.main import app

def test_skill_extraction():
    skills = extract_skills("PYTHON, FastAPI, Docker and SQL")
    assert {"python", "fastapi", "docker", "sql"}.issubset(set(skills))

def test_analysis_scores_and_skill_gaps():
    resume = """Professional Summary
    Python developer with SQL experience.
    Skills
    Python SQL Git
    Projects
    Developed a small data dashboard.
    Education
    Bachelor of Computer Applications
    """
    result = analyze_resume(resume, "Python developer with FastAPI, SQL, Docker and AWS.")
    assert 0 <= result["ats_score"] <= 100
    assert 0 <= result["job_match_score"] <= 100
    assert "python" in result["matched_skills"]
    assert "docker" in result["missing_skills"]

def test_health():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_rejects_wrong_file_type():
    response = TestClient(app).post(
        "/api/analyze",
        files={"resume": ("resume.txt", b"hello", "text/plain")},
        data={"job_description": "A sufficiently long job description for a test."},
    )
    assert response.status_code == 415
