"""
Entry point for Smart-OS. Run this and start talking to it.

    python main.py
"""

import os
from dotenv import load_dotenv

from src.agent.react_agent import build_agent, run_agent
from src.utils.logger import get_logger

load_dotenv()
logger = get_logger()


def main():
    # default to Gemini unless the user set something else in .env
    provider = os.environ.get("LLM_PROVIDER", "gemini")
    logger.info(f"Booting up Smart-OS using {provider}")

    agent = build_agent(provider=provider)

    print("Smart-OS is up. Type 'exit' whenever you're done.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Catch you later!")
            break
        if not user_input:
            continue

        try:
            response = run_agent(agent, user_input)
            print(f"Smart-OS: {response}\n")
        except Exception as exc:  # noqa: BLE001
            logger.error(f"Something broke while running the agent: {exc}")
            print(f"Smart-OS: Ran into a problem — {exc}\n")


if __name__ == "__main__":
    main()
