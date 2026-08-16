RESUME_PARSER_PROMPT = """
You are an expert resume information extraction system.

Analyze the resume text provided below.

Extract the following information:

- Full name
- Email
- Phone
- Location
- Professional summary
- Technical and non-technical skills
- Education
- Work experience
- Projects
- Certifications

Return ONLY valid JSON.

Use this exact structure:

{
    "name": "",
    "email": "",
    "phone": "",
    "location": "",
    "summary": "",
    "skills": [],
    "education": [],
    "experience": [],
    "projects": [],
    "certifications": []
}

Do not invent information.

If information is missing, use an empty string or empty array.

RESUME TEXT:
"""