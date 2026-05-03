"""
text_splitter.py
----------------
Splits loaded documents into retrieval-sized chunks.

Purpose:
    Takes the full-length ``Document`` objects from the loader and splits
    them into smaller overlapping chunks that are suitable for embedding
    and vector search.

Architecture Role:
    Second stage of the ingestion pipeline (after loading, before
    embedding).

Why RecursiveCharacterTextSplitter?
    It tries to split on natural boundaries (double newlines, single
    newlines, sentences, words) in that order, so chunks tend to align
    with paragraph or section boundaries rather than cutting mid-sentence.

Chunk settings rationale:
    • chunk_size = 800    – Large enough to hold a complete policy section
                            or FAQ answer, small enough for precise
                            retrieval and low embedding cost.
    • chunk_overlap = 150 – Sentences near chunk boundaries appear in both
                            neighbouring chunks, preventing information loss.
"""

from __future__ import annotations

from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from ai_support_agent.config.settings import CHUNK_SIZE, CHUNK_OVERLAP
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


def split_documents(documents: List[Document]) -> List[Document]:
    """
    Split *documents* into overlapping chunks using
    ``RecursiveCharacterTextSplitter``.

    Metadata from the parent document is propagated to every child chunk.
    An additional ``chunk_index`` metadata field is set on each chunk for
    ordering.

    Args:
        documents: Full-length Document objects from the loader.

    Returns:
        List of chunked Document objects.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""],
        is_separator_regex=False,
    )

    chunks = splitter.split_documents(documents)

    # Annotate each chunk with its positional index within its parent doc.
    # Useful for ordering results later.
    source_counter: dict[str, int] = {}
    for chunk in chunks:
        src = chunk.metadata.get("source", "unknown")
        idx = source_counter.get(src, 0)
        chunk.metadata["chunk_index"] = idx
        source_counter[src] = idx + 1

    logger.info(
        "Split %d document(s) into %d chunk(s)  [size=%d, overlap=%d]",
        len(documents),
        len(chunks),
        CHUNK_SIZE,
        CHUNK_OVERLAP,
    )
    return chunks
