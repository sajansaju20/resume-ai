import requests
import json


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:7b"


def improve_resume(resume: dict):

    prompt = f"""
You are an expert technical resume reviewer.

Review this resume:

{json.dumps(resume, indent=2)}

Provide practical improvements.

Return ONLY valid JSON:

{{
    "overall_feedback": "",
    "summary_improvements": [],
    "skill_improvements": [],
    "project_improvements": [],
    "experience_improvements": [],
    "ats_improvements": []
}}

Rules:

- Do not invent experience.
- Do not invent certifications.
- Do not invent projects.
- Do not change factual information.
- Focus on clarity, impact and ATS compatibility.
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