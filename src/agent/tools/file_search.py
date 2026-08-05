"""Lets the agent search for files, folders, and apps by what they mean, not just their name."""

import os

from langchain.tools import tool
from langchain_community.vectorstores import FAISS

from src.vectorstore.embeddings import get_embeddings_model

INDEX_DIR = os.environ.get("FAISS_INDEX_DIR", "faiss_index")

_vectorstore = None


def _load_vectorstore():
    # only load this once and reuse it — no point rebuilding it on every search
    global _vectorstore
    if _vectorstore is None:
        if not os.path.exists(INDEX_DIR):
            raise FileNotFoundError(
                f"No index found at '{INDEX_DIR}' yet — run "
                "src/vectorstore/build_index.py first."
            )
        embeddings = get_embeddings_model()
        _vectorstore = FAISS.load_local(
            INDEX_DIR, embeddings, allow_dangerous_deserialization=True
        )
    return _vectorstore


@tool
def search_files(query: str, top_k: int = 5) -> str:
    """Find files, folders, or apps that match what the user described.

    Args:
        query: what the user is looking for, in plain language.
        top_k: how many results to bring back.

    Returns:
        A short list of the closest matches with their paths.
    """
    vectorstore = _load_vectorstore()
    results = vectorstore.similarity_search(query, k=top_k)

    if not results:
        return f"Couldn't find anything matching '{query}'."

    lines = [f"- {doc.page_content} → {doc.metadata.get('path')}" for doc in results]
    return "Here's what I found:\n" + "\n".join(lines)
