"""
reranker.py
-----------
Re-scores and re-orders retrieved documents by relevance.

Purpose:
    The initial retrieval stage casts a wide net.  This module uses the
    LLM to score each document's relevance to the query, then selects
    only the top-scoring ones.  This eliminates noise that would
    otherwise dilute the context window.

Architecture Role:
    Post-retrieval filtering step — runs after hybrid search and before
    context compression.

Scoring approach:
    We ask the LLM to rate each chunk's relevance on a 1-10 scale.
    This is cheaper than cross-encoder reranking but still very
    effective for moderate result set sizes (≤20 docs).
"""

from __future__ import annotations

import json
from typing import List

from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from ai_support_agent.config.settings import (
    GROQ_API_KEY,
    LLM_MODEL_FAST,
    TOP_K_RERANK,
)
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

_RERANK_BATCH_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            (
                "You are a relevance scoring engine.  Given a user query and "
                "several text passages, score EACH passage's relevance to the "
                "query on a scale of 1 (irrelevant) to 10 (perfectly relevant).\n"
                "Output ONLY a JSON array of integers, one score per passage, "
                "in the same order.  Example: [8, 3, 7]\n"
                "No explanation, no keys — just the array."
            ),
        ),
        (
            "human",
            "Query: {query}\n\n{passages}",
        ),
    ]
)


def rerank_documents(
    query: str,
    documents: List[Document],
    top_k: int = TOP_K_RERANK,
) -> List[Document]:
    """
    Re-rank *documents* by LLM-assessed relevance to *query* in a
    **single** LLM call (batch scoring).
    """
    if not documents:
        return []

    # Build numbered passages block
    passages_block = "\n\n".join(
        f"--- Passage {i+1} ---\n{doc.page_content[:500]}"
        for i, doc in enumerate(documents)
    )

    llm = ChatGroq(
        model=LLM_MODEL_FAST,
        temperature=0.0,
        max_tokens=100,
        groq_api_key=GROQ_API_KEY,
    )
    try:
        result = llm.invoke(
            _RERANK_BATCH_PROMPT.format_messages(
                query=query, passages=passages_block
            )
        )
        scores = json.loads(result.content.strip())
        if not isinstance(scores, list):
            scores = [5] * len(documents)
    except Exception:
        logger.warning("Batch reranking failed — keeping original order.", exc_info=True)
        scores = list(range(len(documents), 0, -1))  # preserve original order

    # Pad/trim scores to match documents length
    while len(scores) < len(documents):
        scores.append(1)
    scores = scores[: len(documents)]

    scored = sorted(zip(scores, documents), key=lambda x: x[0], reverse=True)
    reranked = [doc for _, doc in scored[:top_k]]
    logger.info(
        "Reranked %d → %d documents (scores: %s)",
        len(documents),
        len(reranked),
        [s for s, _ in scored[:top_k]],
    )
    return reranked
