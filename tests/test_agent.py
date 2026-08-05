"""
Quick sanity checks for the tools — nothing that needs live API keys,
just making sure the basics don't break.
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.agent.tools.app_launcher import open_path


def test_open_path_missing_file():
    result = open_path.invoke({"path": "/definitely/not/a/real/path/123.txt"})
    assert "doesn't exist" in result


def test_open_path_existing_file(tmp_path):
    test_file = tmp_path / "sample.txt"
    test_file.write_text("hello")
    result = open_path.invoke({"path": str(test_file)})
    assert "Opened" in result or "Couldn't open" in result


if __name__ == "__main__":
    test_open_path_missing_file()
    print("Basic tests passed.")
