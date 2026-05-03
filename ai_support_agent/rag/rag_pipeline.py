"""
rag_pipeline.py
---------------
Top-level orchestrator that ties retrieval + generation into one call.

Purpose:
    Provides a single ``run()`` function consumed by the Streamlit UI.
    Internally it:
        1. Loads the vector store (lazy, cached).
        2. Runs the full retrieval pipeline.
        3. Generates the answer.
        4. Formats source citations.
        5. Returns a structured response dict.

Architecture Role:
    Thin glue layer between the retrieval system and the presentation
    layer.  No business logic lives here — it delegates to specialised
    modules.

Response schema:
    {
        "answer": str,
        "sources": [{"source": ..., "section": ..., "category": ...}],
        "sources_text": str,           # human-readable citation block
        "category": str,               # classified query category
        "rewritten_query": str,
    }
"""

from __future__ import annotations

from typing import Any, Dict

from langchain_chroma import Chroma

from ai_support_agent.ingestion.vector_indexer import load_vectorstore
from ai_support_agent.retrieval.retriever import retrieve
from ai_support_agent.rag.answer_generator import generate_answer
from ai_support_agent.rag.source_formatter import format_sources, citations_to_text
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

# Module-level cache for the vector store.
_vectorstore: Chroma | None = None


def _get_vectorstore() -> Chroma:
    """Lazy-load and cache the vector store."""
    global _vectorstore
    if _vectorstore is None:
        _vectorstore = load_vectorstore()
    return _vectorstore


def run(query: str) -> Dict[str, Any]:
    """
    Execute the full RAG pipeline for a user *query*.

    Steps:
        1. Retrieve context (rewrite → classify → route → multi-query →
           hybrid search → rerank → compress).
        2. Generate a grounded answer.
        3. Format source citations.

    Args:
        query: Natural-language user question.

    Returns:
        Structured response dict — see module docstring for schema.
    """
    logger.info("=" * 60)
    logger.info("RAG pipeline invoked: %s", query)

    vectorstore = _get_vectorstore()

    # --- Retrieval ---
    retrieval_result = retrieve(query, vectorstore)
    documents = retrieval_result["documents"]
    category = retrieval_result["category"]
    rewritten = retrieval_result["rewritten_query"]

    # --- Generation ---
    answer = generate_answer(query, documents)

    # --- Citation formatting ---
    sources = format_sources(documents)
    sources_text = citations_to_text(sources)

    response = {
        "answer": answer,
        "sources": sources,
        "sources_text": sources_text,
        "category": category,
        "rewritten_query": rewritten,
    }

    logger.info("RAG pipeline complete — category=%s, sources=%d", category, len(sources))
    return response
