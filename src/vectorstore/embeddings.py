"""Config for the embedding model that powers file/app search."""

import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings


def get_embeddings_model():
    """Returns Google's text embedding model, used to turn file names into vectors."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("Couldn't find GEMINI_API_KEY — check your .env file.")

    return GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        google_api_key=api_key,
    )
