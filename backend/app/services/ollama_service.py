
import logging

import requests

logger = logging.getLogger(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:latest"


def generate_ai_response(
    prompt: str,
    system_prompt: str | None = None,
) -> str:

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    if system_prompt:
        payload["system"] = system_prompt

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120,
        )

        response.raise_for_status()

        result = response.json()
        ai_response = result.get("response", "").strip()

        if not ai_response:
            raise ValueError("Ollama returned an empty response.")

        return ai_response

    except requests.RequestException:
        logger.exception("Ollama API request failed.")
        raise
