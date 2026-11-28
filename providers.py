"""Thin wrappers so the app can use either OpenAI or Gemini with one function."""

import os

# Model names change over time. Override in .env if these are retired.
DEFAULT_MODELS = {
    "openai": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    "gemini": os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
}


def available_providers() -> list[str]:
    found = []
    if os.getenv("OPENAI_API_KEY"):
        found.append("openai")
    if os.getenv("GEMINI_API_KEY"):
        found.append("gemini")
    return found


def generate(provider: str, system: str, user: str, temperature: float) -> str:
    """Send a prompt to the chosen provider and return the text response."""
    if provider == "openai":
        return _openai(system, user, temperature)
    if provider == "gemini":
        return _gemini(system, user, temperature)
    raise ValueError(f"Unknown provider: {provider}")


def _openai(system: str, user: str, temperature: float) -> str:
    from openai import OpenAI

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model=DEFAULT_MODELS["openai"],
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    return response.choices[0].message.content.strip()


def _gemini(system: str, user: str, temperature: float) -> str:
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(
        model=DEFAULT_MODELS["gemini"],
        contents=user,
        config=types.GenerateContentConfig(
            system_instruction=system,
            temperature=temperature,
        ),
    )
    return response.text.strip()
