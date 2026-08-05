"""
This is where the agent actually gets assembled — the LLM, the tools,
and a bit of memory so it doesn't forget what you just asked it.
"""

import os

from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from src.llm.gemini_client import get_gemini_llm
from src.llm.gpt_client import get_gpt_llm
from src.agent.tools import get_all_tools
from src.agent.prompts import SYSTEM_PROMPT


def build_agent(provider: str = "gemini"):
    """
    Puts together a LangGraph React Agent.

    provider: "gemini" or "gpt" — whichever model you'd rather have driving.
    """
    if provider == "gpt":
        llm = get_gpt_llm()
    else:
        llm = get_gemini_llm()

    tools = get_all_tools()
    # keeps track of conversation state so follow-up messages make sense
    checkpointer = MemorySaver()

    agent = create_react_agent(
        model=llm,
        tools=tools,
        checkpointer=checkpointer,
        state_modifier=SYSTEM_PROMPT,
    )
    return agent


def run_agent(agent, user_input: str, thread_id: str = "default-session"):
    """Sends one message to the agent and hands back whatever it said."""
    config = {"configurable": {"thread_id": thread_id}}
    result = agent.invoke({"messages": [("user", user_input)]}, config=config)
    final_message = result["messages"][-1]
    return getattr(final_message, "content", str(final_message))
