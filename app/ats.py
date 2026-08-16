def analyze_ats(resume: dict):

    issues = []
    suggestions = []

    if not resume.get("name"):
        issues.append("Missing candidate name")

    if not resume.get("email"):
        issues.append("Missing email")

    if not resume.get("phone"):
        issues.append("Missing phone number")

    if not resume.get("summary"):
        issues.append("Missing professional summary")

    if not resume.get("skills"):
        issues.append("Skills section is missing")

    if not resume.get("experience"):
        issues.append("Experience section is missing")

    if not resume.get("projects"):
        issues.append("Projects section is missing")

    if not resume.get("education"):
        issues.append("Education section is missing")

    if issues:
        ats_score = max(
            100 - len(issues) * 10,
            0
        )
    else:
        ats_score = 100

    if ats_score < 80:
        suggestions.append(
            "Improve resume structure and completeness."
        )

    if not resume.get("summary"):
        suggestions.append(
            "Add a concise professional summary."
        )

    if not resume.get("skills"):
        suggestions.append(
            "Add a dedicated skills section."
        )

    return {
        "ats_score": ats_score,
        "issues": issues,
        "suggestions": suggestions
    }