"""
Builds the FAISS index that lets the agent find your files by meaning
instead of exact filename matches.

Run it like:
    python src/vectorstore/build_index.py --path ~/Documents
"""

import argparse
import os

from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document

from src.vectorstore.embeddings import get_embeddings_model

DEFAULT_INDEX_DIR = os.environ.get("FAISS_INDEX_DIR", "faiss_index")


def collect_file_metadata(root_path: str):
    """
    Walks through a folder and grabs just the names and paths of everything
    inside it. We deliberately skip file contents here — indexing names is
    fast, and it means nothing sensitive ends up sitting in the vector store.
    """
    documents = []
    root_path = os.path.expanduser(root_path)

    for dirpath, dirnames, filenames in os.walk(root_path):
        for name in dirnames + filenames:
            full_path = os.path.join(dirpath, name)
            documents.append(
                Document(
                    page_content=name,
                    metadata={"path": full_path},
                )
            )
    return documents


def build_and_save_index(root_path: str, index_dir: str = DEFAULT_INDEX_DIR):
    embeddings = get_embeddings_model()
    documents = collect_file_metadata(root_path)

    if not documents:
        print(f"Didn't find anything under {root_path} — double check the path.")
        return

    print(f"Indexing {len(documents)} files and folders from {root_path}...")
    vectorstore = FAISS.from_documents(documents, embeddings)
    vectorstore.save_local(index_dir)
    print(f"Done. Index saved to {index_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build a FAISS index over your files")
    parser.add_argument(
        "--path",
        type=str,
        default=os.environ.get("SEARCH_ROOT_DIR", "~/Documents"),
        help="Which folder to index",
    )
    args = parser.parse_args()
    build_and_save_index(args.path)
