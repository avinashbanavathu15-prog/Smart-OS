"""Pulls together every tool the agent has access to."""

from src.agent.tools.file_search import search_files
from src.agent.tools.app_launcher import open_path
from src.agent.tools.github_push import push_to_github
from src.agent.tools.gmail_tool import get_gmail_tools


def get_all_tools():
    """Builds the full tool list for the agent. Gmail is optional — if it's
    not set up, the rest of the app still works fine without it."""
    tools = [search_files, open_path, push_to_github]
    try:
        tools.extend(get_gmail_tools())
    except Exception as exc:  # noqa: BLE001
        print(f"[heads up] Gmail tools didn't load: {exc}")
    return tools
