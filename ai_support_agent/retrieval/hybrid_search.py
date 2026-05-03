"""
hybrid_search.py
----------------
Combines dense (embedding) retrieval with keyword search.

Purpose:
    Pure vector search can miss results when the user's exact
    terminology matters (e.g., product codes, section titles).  Keyword
    search catches those cases.  This module runs both approaches and
    fuses the results via Reciprocal Rank Fusion (RRF).

Architecture Role:
    Core retrieval step that feeds into reranking.  Invoked by the
    orchestrating ``retriever.py`` module.

Hybrid strategy:
    1. **Dense search** — ChromaDB nearest-neighbour on embeddings.
    2. **Keyword search** — simple case-insensitive substring match
       over all chunk texts stored in the collection.  (In production
       this would be a BM25 index; here we simulate it for portability.)
    3. **Reciprocal Rank Fusion** — merges both ranked lists into a
       single ranking that rewards chunks appearing in both.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from langchain_core.documents import Document
from langchain_chroma import Chroma

from ai_support_agent.config.settings import TOP_K_RETRIEVAL
from ai_support_agent.utils.helpers import deduplicate_documents
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


def _keyword_search(
    vectorstore: Chroma,
    query: str,
    k: int,
    where: Optional[Dict[str, Any]] = None,
) -> List[Document]:
    """
    Simple keyword retrieval over the collection.

    ChromaDB supports a ``where_document`` filter for substring matching.
    We use this to emulate BM25-style keyword retrieval.
    """
    try:
        # ChromaDB's where_document allows $contains filtering.
        results = vectorstore.get(
            where_document={"$contains": query.split()[0]},  # use first keyword
            where=where,
            include=["documents", "metadatas"],
        )
        docs = []
        if results and results["documents"]:
            for text, meta in zip(results["documents"], results["metadatas"]):
                # Score by simple keyword overlap count
                score = sum(1 for word in query.lower().split() if word in text.lower())
                if score > 0:
                    docs.append((score, Document(page_content=text, metadata=meta)))
            # Sort by overlap score descending
            docs.sort(key=lambda x: x[0], reverse=True)
            return [d for _, d in docs[:k]]
    except Exception:
        logger.debug("Keyword search fallback failed — returning empty.", exc_info=True)
    return []


def _reciprocal_rank_fusion(
    ranked_lists: List[List[Document]], k_constant: int = 60
) -> List[Document]:
    """
    Merge multiple ranked lists using Reciprocal Rank Fusion (RRF).

    RRF score for a document *d* across lists *L*:

        RRF(d) = Σ  1 / (k + rank_l(d))     for each list l

    Higher is better.  *k_constant* is a smoothing parameter (default 60
    per the original paper, Cormack et al. 2009).
    """
    doc_scores: dict[str, float] = {}
    doc_map: dict[str, Document] = {}

    for ranked in ranked_lists:
        for rank, doc in enumerate(ranked, start=1):
            key = doc.page_content[:200]  # use content prefix as key
            doc_scores[key] = doc_scores.get(key, 0.0) + 1.0 / (k_constant + rank)
            doc_map.setdefault(key, doc)

    # Sort by RRF score descending.
    sorted_keys = sorted(doc_scores, key=doc_scores.get, reverse=True)  # type: ignore[arg-type]
    return [doc_map[k] for k in sorted_keys]


def hybrid_search(
    vectorstore: Chroma,
    query: str,
    k: int = TOP_K_RETRIEVAL,
    where: Optional[Dict[str, Any]] = None,
) -> List[Document]:
    """
    Execute a hybrid (dense + keyword) search and fuse results via RRF.

    Args:
        vectorstore: Open Chroma vector store.
        query:       Search query string.
        k:           Number of results to return.
        where:       Optional ChromaDB metadata filter.

    Returns:
        Fused list of Document objects, ordered by RRF score.
    """
    # --- Dense retrieval (embedding similarity) ---
    search_kwargs: dict[str, Any] = {"k": k}
    if where:
        search_kwargs["filter"] = where

    dense_results = vectorstore.similarity_search(query, **search_kwargs)
    logger.debug("Dense search returned %d results", len(dense_results))

    # --- Keyword retrieval ---
    keyword_results = _keyword_search(vectorstore, query, k=k, where=where)
    logger.debug("Keyword search returned %d results", len(keyword_results))

    # --- Fusion ---
    fused = _reciprocal_rank_fusion([dense_results, keyword_results])
    fused = deduplicate_documents(fused)[:k]

    logger.info("Hybrid search returned %d fused results for '%s'", len(fused), query[:80])
    return fused
