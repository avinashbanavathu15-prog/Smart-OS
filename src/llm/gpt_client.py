"""Same idea as gemini_client.py, just for GPT."""

import os
from langchain_openai import ChatOpenAI


def get_gpt_llm(model: str = "gpt-4o", temperature: float = 0.2):
    """Spins up a GPT chat model, ready to hand to the agent."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError("Couldn't find OPENAI_API_KEY — check your .env file.")

    return ChatOpenAI(
        model=model,
        api_key=api_key,
        temperature=temperature,
    )
