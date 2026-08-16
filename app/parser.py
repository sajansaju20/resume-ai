import json
import requests

from app.prompts import RESUME_PARSER_PROMPT


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:7b"


def parse_resume(resume_text: str):

    prompt = RESUME_PARSER_PROMPT + "\n" + resume_text

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            }
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    llm_response = result.get("response", "").strip()

    if not llm_response:
        raise ValueError(
            "Ollama returned an empty response."
        )

    print("\nLLM RESPONSE:")
    print(llm_response[:2000])

    try:
        return json.loads(llm_response)

    except json.JSONDecodeError as e:

        raise ValueError(
            f"LLM returned invalid JSON: {e}"
        )