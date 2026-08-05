"""Hooks up Gmail so the agent can search, draft, and send messages."""

import os

from langchain_community.agent_toolkits import GmailToolkit
from langchain_community.tools.gmail.utils import (
    build_resource_service,
    get_gmail_credentials,
)

CREDENTIALS_PATH = os.environ.get("GMAIL_CREDENTIALS_PATH", "credentials.json")
TOKEN_PATH = os.environ.get("GMAIL_TOKEN_PATH", "token.json")

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/gmail.send",
]


def get_gmail_tools():
    """Logs into Gmail and hands back the tools LangChain's toolkit gives us —
    search, create draft, send message.
    """
    credentials = get_gmail_credentials(
        token_file=TOKEN_PATH,
        scopes=SCOPES,
        client_secrets_file=CREDENTIALS_PATH,
    )
    api_resource = build_resource_service(credentials=credentials)
    toolkit = GmailToolkit(api_resource=api_resource)
    return toolkit.get_tools()
