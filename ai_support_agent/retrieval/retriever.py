"""
retriever.py
------------
Orchestrates the full multi-stage retrieval pipeline.

Purpose:
    This is the main entry-point for the retrieval subsystem.  It ties
    together every retrieval component in the correct order:

        1. Query Rewriting      → optimise the search query
        2. Query Classification → determine the topic category
        3. Query Routing        → build a metadata filter
        4. Hybrid Retrieval     → dense + keyword search
        5. Reranking            → score and select best chunks
        6. Context Compression  → extract relevant sentences
        7. Retrieval Validation → detect and handle retrieval failure

Architecture Role:
    Single public API (``retrieve()``) consumed by the RAG pipeline.
    All complexity is hidden behind this function.

Retrieval Validation:
    After retrieval, we check if the returned documents are likely
    relevant.  If all documents score poorly during reranking (all
    scores ≤ 3), we retry with the rewritten query expanded and
    without any category filter (broader search).
"""

from __future__ import annotations

import concurrent.futures
from typing import Any, Dict, List, Optional

from langchain_core.documents import Document
from langchain_chroma import Chroma

from ai_support_agent.config.settings import (
    TOP_K_RETRIEVAL,
)
from ai_support_agent.retrieval.query_rewriter import rewrite_query
from ai_support_agent.retrieval.query_classifier import classify_query
from ai_support_agent.retrieval.query_router import get_retrieval_filter
from ai_support_agent.retrieval.hybrid_search import hybrid_search
from ai_support_agent.retrieval.reranker import rerank_documents
from ai_support_agent.retrieval.context_filter import compress_context
from ai_support_agent.utils.helpers import deduplicate_documents
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


# ---- Main retrieval orchestrator --------------------------------------------


def retrieve(
    query: str,
    vectorstore: Chroma,
) -> Dict[str, Any]:
    """
    Execute the full retrieval pipeline with parallelised + batched LLM calls.

    Steps:
        1. Rewrite + Classify  → **parallel** (2 LLM calls at once via threads)
        2. Route (no LLM)
        3. Hybrid retrieval (no LLM)
        4. Reranking           → **1 batched LLM call**
        5. Context compression → **1 batched LLM call**

    Total: 4 LLM round-trips (rewrite ∥ classify counted as 1 wall-clock)
    """
    # 1+2. Rewrite and classify IN PARALLEL — saves ~1-2s
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        fut_rewrite = pool.submit(rewrite_query, query)
        fut_classify = pool.submit(classify_query, query)
        rewritten = fut_rewrite.result()
        category = fut_classify.result()

    # 3. Route
    where_filter = get_retrieval_filter(category)

    # 4. Hybrid retrieval (embedding + keyword, no LLM)
    all_docs = hybrid_search(vectorstore, rewritten, k=TOP_K_RETRIEVAL, where=where_filter)
    all_docs = deduplicate_documents(all_docs)
    logger.info("Unique docs after hybrid search: %d", len(all_docs))

    # 5. Batch reranking (1 LLM call)
    reranked = rerank_documents(rewritten, all_docs)

    if not reranked:
        logger.warning("No documents survived reranking — retrying broad search.")
        broad_docs = hybrid_search(vectorstore, rewritten, k=TOP_K_RETRIEVAL, where=None)
        reranked = rerank_documents(rewritten, broad_docs)

    # 6. Batch context compression (1 LLM call)
    compressed = compress_context(rewritten, reranked)

    logger.info(
        "Retrieval complete: %d final documents for query '%s'",
        len(compressed),
        query[:80],
    )

    return {
        "documents": compressed,
        "category": category,
        "rewritten_query": rewritten,
    }
