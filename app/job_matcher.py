import requests
import json


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:7b"


def match_resume_to_job(resume: dict, job_description: str):

    prompt = f"""
You are an expert ATS resume analyzer.

Compare the candidate resume against the job description.

RESUME:

{json.dumps(resume, indent=2)}

JOB DESCRIPTION:

{job_description}

Return ONLY valid JSON.

Use this structure:

{{
    "match_score": 0,
    "matching_skills": [],
    "missing_skills": [],
    "matching_experience": [],
    "recommendations": []
}}

Rules:

1. match_score must be between 0 and 100.
2. Identify skills appearing in both.
3. Identify important job skills missing from the resume.
4. Identify relevant experience.
5. Give practical recommendations.
6. Do not invent candidate experience.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=120
    )

    response.raise_for_status()

    return json.loads(
        response.json()["response"]
    )