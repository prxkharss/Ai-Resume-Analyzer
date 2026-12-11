import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = {
    "python", "java", "javascript", "typescript", "c++", "c#", "sql", "html",
    "css", "react", "node.js", "fastapi", "django", "flask", "spring", "git",
    "github", "docker", "kubernetes", "aws", "azure", "gcp", "machine learning",
    "deep learning", "nlp", "tensorflow", "pytorch", "scikit-learn", "pandas",
    "numpy", "opencv", "rest api", "mongodb", "postgresql", "mysql", "firebase",
    "figma", "canva", "photoshop", "illustrator", "power bi", "excel",
    "communication", "problem solving", "data analysis", "agile"
}
SECTIONS = {
    "summary": r"\b(summary|profile|objective|about me|professional summary)\b",
    "experience": r"\b(experience|work experience|employment|internship)\b",
    "education": r"\b(education|academic background|qualification)\b",
    "skills": r"\b(skills|technical skills|technologies|core competencies)\b",
    "projects": r"\b(projects|personal projects|academic projects)\b",
    "certifications": r"\b(certifications|certificates|licenses)\b",
}

def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def extract_skills(text):
    normalized = normalize(text)
    found = []
    for skill in sorted(SKILLS, key=len, reverse=True):
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(found)

def calculate_similarity(resume, job_description):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    try:
        matrix = vectorizer.fit_transform([resume, job_description])
    except ValueError:
        return 0.0
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])

def keyword_coverage(resume, job_description):
    job_terms = set(re.findall(r"\b[a-z][a-z0-9+#.-]{2,}\b", normalize(job_description)))
    resume_terms = set(re.findall(r"\b[a-z][a-z0-9+#.-]{2,}\b", normalize(resume)))
    return len(job_terms & resume_terms) / len(job_terms) if job_terms else 0.0

def analyze_resume(resume, job_description):
    resume_text, job_text = normalize(resume), normalize(job_description)
    resume_skills, job_skills = extract_skills(resume_text), extract_skills(job_text)
    matched = sorted(set(resume_skills) & set(job_skills))
    missing = sorted(set(job_skills) - set(resume_skills))
    similarity = calculate_similarity(resume_text, job_text)
    keyword_score = keyword_coverage(resume_text, job_text)
    skill_score = len(matched) / len(job_skills) if job_skills else keyword_score
    sections = [name for name, pattern in SECTIONS.items() if re.search(pattern, resume_text)]

    # Heuristic indicators for learning; not commercial ATS scores.
    ats = round(100 * (0.65 * skill_score + 0.35 * keyword_score))
    section_score = len(sections) / len(SECTIONS)
    breadth_score = min(1.0, len(resume_skills) / 12)
    quality = round(100 * (0.55 * ats / 100 + 0.30 * section_score + 0.15 * breadth_score))
    match = round(similarity * 100)

    recommendations = []
    if match < 45:
        recommendations.append("Reorder relevant experience and projects to better reflect the role's genuine requirements.")
    if missing:
        recommendations.append("Review the missing skills list. Include a skill only if you genuinely have it and can support it with evidence.")
    if "summary" not in sections:
        recommendations.append("Add a concise professional summary tailored to the role.")
    if "projects" not in sections:
        recommendations.append("Add relevant projects with your contribution, tools used, and measurable outcomes.")
    if "experience" not in sections:
        recommendations.append("Add internships, freelance work, volunteering, or other relevant experience if applicable.")
    if not re.search(r"\b(increased|reduced|built|developed|improved|created|automated|designed|led)\b", resume_text):
        recommendations.append("Use clear action verbs and quantify outcomes where accurate.")
    if not recommendations:
        recommendations.append("Good baseline structure. Tailor the order and evidence of your experience to each application.")

    return {
        "ats_score": max(0, min(100, ats)),
        "job_match_score": max(0, min(100, match)),
        "quality_score": max(0, min(100, quality)),
        "semantic_similarity": round(similarity, 3),
        "keyword_coverage": round(keyword_score, 3),
        "skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "sections_detected": sections,
        "recommendations": recommendations,
        "resume_length_words": len(resume.split()),
        "disclaimer": "Heuristic guidance only; not a commercial ATS score or hiring prediction."
    }
