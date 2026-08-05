# Smart-OS

An AI assistant that sits on top of your computer and lets you control it by just talking to it — open apps, find files, push code, send emails, all from one chat window.

I built this because I got tired of switching between five different windows just to find a file, open VS Code, and fire off an email. Smart-OS wires a LangGraph agent up to Gemini and GPT so it can figure out what you actually mean and pick the right tool for the job.

## What it does

- Runs a conversational agent (LangGraph's React Agent) that can call Gemini or GPT depending on which one you want to use
- Finds files, folders, and apps by meaning, not just exact filenames — powered by FAISS and Google's text embedding model
- Opens whatever it finds, on Windows, Mac, or Linux
- Commits and pushes your changes to GitHub when you ask it to
- Reads, drafts, and sends emails through Gmail using LangChain's Gmail toolkit

## How it fits together

```
You type something
       │
       ▼
LangGraph React Agent  ──►  Gemini or GPT decides what to do
       │
       ├──► FAISS + embeddings → finds the file/app you meant
       ├──► opens it
       ├──► pushes to GitHub
       └──► handles Gmail (search / draft / send)
```

## Stack

Python, LangChain, LangGraph, Gemini API, GPT, FAISS, Google's Generative AI embeddings, PyGithub, Gmail API

## Getting it running

Clone it:
```bash
git clone https://github.com/<your-username>/smart-os.git
cd smart-os
```

Set up a virtual environment:
```bash
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
```

Install everything:
```bash
pip install -r requirements.txt
```

Copy the example env file and drop in your own keys:
```bash
cp .env.example .env
```

You'll need:
| Variable | What it's for |
|---|---|
| `GEMINI_API_KEY` | Talks to Gemini |
| `OPENAI_API_KEY` | Talks to GPT |
| `GOOGLE_APPLICATION_CREDENTIALS` | Needed for the embedding model |
| `GITHUB_TOKEN` | Lets the agent push commits for you |
| `GMAIL_CLIENT_ID` / `GMAIL_CLIENT_SECRET` | OAuth for Gmail access |

Build the search index over whatever folder you want it to know about:
```bash
python src/vectorstore/build_index.py --path ~/Documents
```

Then just run it:
```bash
python main.py
```

## Things you can say to it

```
open my resume folder
find that budget spreadsheet
push my changes with the message "fixed login bug"
check my inbox for anything from John
draft an email to sarah@example.com about tomorrow's meeting
```

## Layout

```
smart-os/
├── main.py                    # where you actually run it from
├── src/
│   ├── agent/
│   │   ├── react_agent.py     # wires the LLM + tools together
│   │   ├── prompts.py         # tells the agent how to behave
│   │   └── tools/
│   │       ├── file_search.py     # semantic search over your files
│   │       ├── app_launcher.py    # actually opens things
│   │       ├── github_push.py     # commit + push
│   │       └── gmail_tool.py      # email stuff
│   ├── vectorstore/
│   │   ├── build_index.py     # builds the FAISS index
│   │   └── embeddings.py      # embedding model config
│   ├── llm/
│   │   ├── gemini_client.py
│   │   └── gpt_client.py
│   └── utils/
│       └── logger.py
├── tests/
├── docs/
└── data/
```

## A note on the risky bits

This thing can send emails and push code on your behalf, so a few things worth knowing:
- No keys or tokens are ever committed — check `.gitignore` if you're curious what's excluded
- I made the agent confirm details (recipient, commit message, etc.) before actually sending or pushing anything, rather than just firing off actions silently
- The file search only ever looks at file and folder *names*, never file contents, so nothing sensitive gets embedded into the vector store

## What's not done yet

- App-launching logic is OS-aware but pretty basic — no fancy app matching yet
- Gmail only for now, no Outlook or generic IMAP support
- Would like to add voice input and some kind of memory across sessions eventually

## License

MIT — see [LICENSE](LICENSE).
