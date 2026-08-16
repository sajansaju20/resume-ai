from app.scoring import calculate_resume_score
from app.ats import analyze_ats
from app.job_matcher import match_resume_to_job
from app.improver import improve_resume


def analyze_resume(resume: dict, job_description: str = ""):

    # Phase 8
    resume_score = calculate_resume_score(resume)

    # Phase 11
    ats_analysis = analyze_ats(resume)

    # Phase 9 + 10
    job_match = None

    if job_description.strip():
        job_match = match_resume_to_job(
            resume,
            job_description
        )

    # Phase 12
    improvements = improve_resume(resume)

    return {
        "resume": resume,

        "resume_score": resume_score,

        "ats_analysis": ats_analysis,

        "job_match": job_match,

        "improvements": improvements
    }