"""
source_formatter.py
-------------------
Formats source citations from retrieved documents.

Purpose:
    Every AI answer must be grounded in specific documents and sections.
    This module extracts and formats citation information from the
    metadata attached to each retrieved chunk.

Architecture Role:
    Post-generation utility that converts raw metadata dicts into
    human-readable citation strings and structured data for the UI.

Citation format example:
    Source: refund_policy.txt | Section: Refund Eligibility | Category: Refund Policy
"""

from __future__ import annotations

from typing import Any, Dict, List

from langchain_core.documents import Document

from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


def _extract_section_title(text: str) -> str:
    """
    Heuristically extract a section/heading from the beginning of a chunk.

    Looks for lines that are ALL-CAPS, numbered headings, or Markdown-style
    headings.  Falls back to a truncated first line.
    """
    for line in text.strip().splitlines()[:5]:
        stripped = line.strip()
        if not stripped:
            continue
        # Detect ALL-CAPS headings or numbered headings
        if (
            stripped.isupper()
            or stripped.startswith("#")
            or (len(stripped) < 80 and stripped[0].isdigit() and "." in stripped[:4])
        ):
            return stripped.rstrip(" :-–—")
    # Fallback: first 60 chars of the first non-empty line.
    for line in text.strip().splitlines():
        if line.strip():
            return line.strip()[:60] + ("…" if len(line.strip()) > 60 else "")
    return "Unknown Section"


def format_sources(documents: List[Document]) -> List[Dict[str, Any]]:
    """
    Build a list of structured citation dicts from retrieved documents.

    Each citation dict contains:
        - source:   filename of the original document
        - section:  best-guess section heading from the chunk text
        - category: topic category tag
        - chunk_index: positional index within the source document

    Args:
        documents: Compressed/final documents from the retrieval pipeline.

    Returns:
        List of citation dicts, one per document, deduplicated by source+section.
    """
    seen = set()
    citations: List[Dict[str, Any]] = []

    for doc in documents:
        source = doc.metadata.get("source", "unknown")
        category = doc.metadata.get("category", "General")
        chunk_idx = doc.metadata.get("chunk_index", "?")
        section = _extract_section_title(doc.page_content)

        key = f"{source}::{section}"
        if key in seen:
            continue
        seen.add(key)

        citations.append(
            {
                "source": source,
                "section": section,
                "category": category,
                "chunk_index": chunk_idx,
            }
        )

    logger.info("Formatted %d source citation(s)", len(citations))
    return citations


def citations_to_text(citations: List[Dict[str, Any]]) -> str:
    """
    Render citation dicts as a human-readable text block.

    Example output::

        📄 Sources:
        1. refund_policy.txt — Refund Eligibility (Refund Policy)
        2. shipping_policy.txt — Delivery Times (Shipping)
    """
    if not citations:
        return ""

    lines = ["📄 **Sources:**"]
    for i, c in enumerate(citations, 1):
        lines.append(
            f"{i}. **{c['source']}** — {c['section']} *({c['category']})*"
        )
    return "\n".join(lines)
