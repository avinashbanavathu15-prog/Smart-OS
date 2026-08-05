# How Smart-OS is put together

## The basic idea

Every message you send goes through a LangGraph React Agent, which figures out
what you're actually asking for and decides which tool (if any) to call.
It can run on either Gemini or GPT — whichever you set in `.env`.

## What happens when you type something

1. You type a message into `main.py`.
2. The agent (`src/agent/react_agent.py`) reads it, guided by the instructions
   in `src/agent/prompts.py`.
3. Depending on what you asked for, it calls one or more tools:
   - `search_files` — looks through a FAISS index built from your file/folder
     names, embedded with Google's `text-embedding-004` model.
   - `open_path` — opens whatever it found, works on Windows, macOS, and Linux.
   - `push_to_github` — stages, commits, and pushes your local changes.
   - the Gmail tools — search, draft, or send an email.
4. Whatever the tools return gets summarized back to you in plain language.

## How file search actually works

```
Your files/folders
      │  (just names + paths, nothing else)
      ▼
build_index.py
      │  (turned into vectors via Google's embeddings)
      ▼
FAISS index (faiss_index/)
      │  (compared against your query at search time)
      ▼
search_files tool → agent → open_path tool
```

## Adding a new tool

If you want to give the agent something new to do:
1. Write a function under `src/agent/tools/` and decorate it with `@tool`.
2. Add it to the list in `get_all_tools()` inside `src/agent/tools/__init__.py`.
3. If it needs its own behavior rules, add a line or two to
   `src/agent/prompts.py` so the agent knows when to use it.
