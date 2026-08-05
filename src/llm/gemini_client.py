"""Small wrapper so the rest of the app doesn't have to think about Gemini setup."""

import os
from langchain_google_genai import ChatGoogleGenerativeAI


def get_gemini_llm(model: str = "gemini-1.5-pro", temperature: float = 0.2):
    """Spins up a Gemini chat model, ready to hand to the agent."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("Couldn't find GEMINI_API_KEY — check your .env file.")

    return ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        convert_system_message_to_human=True,
    )
