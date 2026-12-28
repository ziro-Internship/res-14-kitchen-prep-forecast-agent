
"""Optional Langfuse tracing for the Kitchen Prep Forecast Agent."""

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def get_langfuse_handler():
    """Return a Langfuse callback handler when credentials are configured."""
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")

    if not public_key or not secret_key:
        return None

    from langfuse import get_client
    from langfuse.langchain import CallbackHandler

    get_client()
    return CallbackHandler()


def flush_langfuse():
    """Send pending traces to Langfuse."""
    if os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"):
        from langfuse import get_client

        get_client().flush()
