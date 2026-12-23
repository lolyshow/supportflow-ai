
import json

import httpx

from app.core.config import settings


async def generate_json(prompt: str) -> dict:
    """
    Generate a JSON response using the configured AI provider.
    """

    if settings.AI_PROVIDER == "ollama":
        return await _generate_with_ollama(prompt)

    if settings.AI_PROVIDER == "openai":
        raise NotImplementedError(
            "OpenAI provider has not been implemented yet."
        )

    raise ValueError(
        f"Unsupported AI provider: {settings.AI_PROVIDER}"
    )


async def _generate_with_ollama(prompt: str) -> dict:
    url = f"{settings.OLLAMA_BASE_URL.rstrip('/')}/api/chat"

    payload = {
        "model": settings.OLLAMA_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    }

    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(url, json=payload)
        response.raise_for_status()

    result = response.json()
    content = result["message"]["content"]

    return json.loads(content)
