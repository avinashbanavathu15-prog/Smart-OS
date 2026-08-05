"""Handles committing and pushing changes to GitHub through plain git commands."""

import os
import subprocess

from langchain.tools import tool

REPO_PATH = os.environ.get("LOCAL_REPO_PATH", ".")


def _run_git(args: list, cwd: str = REPO_PATH) -> str:
    result = subprocess.run(
        ["git"] + args, cwd=cwd, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return result.stdout.strip()


@tool
def push_to_github(commit_message: str, branch: str = "main") -> str:
    """Stages everything, commits it, and pushes to GitHub.

    Assumes GITHUB_TOKEN (or some other git auth method) is already set up —
    this doesn't handle authentication itself.

    Args:
        commit_message: what to say in the commit.
        branch: which branch to push to.

    Returns:
        A short summary of what happened.
    """
    try:
        _run_git(["add", "."])
        status = _run_git(["status", "--porcelain"])
        if not status:
            return "Nothing's changed, so there's nothing to push."

        _run_git(["commit", "-m", commit_message])
        _run_git(["push", "origin", branch])
        return f"Pushed to '{branch}' with the message: \"{commit_message}\""
    except RuntimeError as exc:
        return f"Push failed: {exc}"
