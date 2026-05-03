"""
helpers.py
----------
Shared utility functions used across the project.

Purpose:
    Small, pure-function helpers that don't belong to any single domain
    module — text cleaning, token counting, formatters, etc.

Architecture Role:
    Utility belt — keeps domain modules focused on their own responsibility.
"""

from __future__ import annotations

import hashlib
import re
from typing import List

import tiktoken


def count_tokens(text: str, model: str = "gpt-4o-mini") -> int:
    """
    Count the number of tokens in *text* for the given model.

    Uses ``tiktoken`` for an accurate count that matches the OpenAI API.
    Falls back to ``cl100k_base`` if the model isn't recognized.
    """
    try:
        enc = tiktoken.encoding_for_model(model)
    except KeyError:
        enc = tiktoken.get_encoding("cl100k_base")
    return len(enc.encode(text))


def clean_text(text: str) -> str:
    """
    Light normalisation of raw document text:
    - collapse runs of whitespace to single spaces
    - strip leading / trailing whitespace per line
    - remove NUL bytes
    """
    text = text.replace("\x00", "")
    text = re.sub(r"[ \t]+", " ", text)
    lines = [line.strip() for line in text.splitlines()]
    return "\n".join(lines)


def stable_hash(text: str) -> str:
    """
    Return a deterministic SHA-256 hex digest for *text*.

    Useful for generating stable document / chunk IDs so that
    re-ingesting the same content doesn't duplicate entries.
    """
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def truncate(text: str, max_chars: int = 200) -> str:
    """Truncate *text* to *max_chars*, appending '…' if shortened."""
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 1] + "…"


def deduplicate_documents(docs: List) -> List:
    """
    Remove duplicate LangChain ``Document`` objects based on their
    ``page_content`` hash.  Preserves original order.
    """
    seen: set[str] = set()
    unique = []
    for doc in docs:
        h = stable_hash(doc.page_content)
        if h not in seen:
            seen.add(h)
            unique.append(doc)
    return unique
