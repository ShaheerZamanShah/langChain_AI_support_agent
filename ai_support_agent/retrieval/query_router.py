"""
query_router.py
---------------
Routes queries to category-specific retrievers based on classification.

Purpose:
    Given a query category (e.g., "Refund Policy"), this module applies
    a ChromaDB metadata filter so that only chunks from the relevant
    source documents are searched.  This dramatically improves retrieval
    precision for category-specific questions.

Architecture Role:
    Third stage of the retrieval pipeline.  Takes the category from
    ``query_classifier`` and produces a ``where`` filter dict that
    ChromaDB can apply when searching.

Example:
    category = "Refund Policy"
    → filter = {"source": {"$in": ["refund_policy.txt"]}}
"""

from __future__ import annotations

from typing import Dict, Any, Optional

from ai_support_agent.config.settings import CATEGORY_SOURCE_MAP
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


def get_retrieval_filter(category: str) -> Optional[Dict[str, Any]]:
    """
    Return a ChromaDB ``where`` filter for the given *category*.

    If the category has mapped sources, we return a filter restricting
    results to those sources.  Otherwise ``None`` is returned (no filter).

    Args:
        category: Classification label (must exist in QUERY_CATEGORIES).

    Returns:
        A dict suitable for ChromaDB's ``where`` parameter, or None.
    """
    sources = CATEGORY_SOURCE_MAP.get(category)

    if not sources:
        logger.info("No source filter for category '%s' — searching all.", category)
        return None

    if len(sources) == 1:
        filter_dict: Dict[str, Any] = {"source": sources[0]}
    else:
        filter_dict = {"source": {"$in": sources}}

    logger.info("Routing '%s' → filter %s", category, filter_dict)
    return filter_dict
