def calculate_resume_score(resume: dict):

    score = 0
    breakdown = {}

    # Skills
    skills = resume.get("skills", [])

    if len(skills) >= 10:
        skill_score = 25
    elif len(skills) >= 6:
        skill_score = 20
    elif len(skills) >= 3:
        skill_score = 15
    else:
        skill_score = 8

    breakdown["skills"] = skill_score
    score += skill_score

    # Experience
    experience = resume.get("experience", [])

    if len(experience) >= 2:
        experience_score = 20
    elif len(experience) == 1:
        experience_score = 15
    else:
        experience_score = 5

    breakdown["experience"] = experience_score
    score += experience_score

    # Projects
    projects = resume.get("projects", [])

    if len(projects) >= 3:
        project_score = 15
    elif len(projects) >= 2:
        project_score = 12
    elif len(projects) == 1:
        project_score = 8
    else:
        project_score = 2

    breakdown["projects"] = project_score
    score += project_score

    # Education
    education = resume.get("education", [])

    education_score = 10 if education else 3

    breakdown["education"] = education_score
    score += education_score

    # Certifications
    certifications = resume.get("certifications", [])

    certification_score = min(
        len(certifications) * 3,
        10
    )

    breakdown["certifications"] = certification_score
    score += certification_score

    # Structure
    structure_score = 10

    required_fields = [
        "name",
        "email",
        "phone",
        "summary"
    ]

    missing = [
        field
        for field in required_fields
        if not resume.get(field)
    ]

    structure_score -= len(missing) * 2

    structure_score = max(structure_score, 0)

    breakdown["structure"] = structure_score
    score += structure_score

    # ATS readiness
    ats_score = 10

    if not resume.get("summary"):
        ats_score -= 3

    if not skills:
        ats_score -= 3

    breakdown["ats"] = max(ats_score, 0)

    score += max(ats_score, 0)

    return {
        "score": min(score, 100),
        "breakdown": breakdown
    }