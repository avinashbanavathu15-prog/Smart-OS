"""Opens whatever file, folder, or app the agent found — works across OSes."""

import os
import platform
import subprocess

from langchain.tools import tool


@tool
def open_path(path: str) -> str:
    """Opens a file, folder, or app using whatever the OS normally uses for it.

    Args:
        path: where the thing lives.

    Returns:
        A quick message saying whether it worked.
    """
    path = os.path.expanduser(path)

    if not os.path.exists(path):
        return f"That path doesn't exist: {path}"

    system = platform.system()
    try:
        if system == "Windows":
            os.startfile(path)  # noqa: S606 - this is the intended behavior here
        elif system == "Darwin":
            subprocess.run(["open", path], check=True)
        else:  # assume Linux / other POSIX
            subprocess.run(["xdg-open", path], check=True)
        return f"Opened it: {path}"
    except Exception as exc:  # noqa: BLE001 - want the agent to see what went wrong
        return f"Couldn't open '{path}': {exc}"
