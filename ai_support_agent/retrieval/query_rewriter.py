"""
query_rewriter.py
-----------------
Rewrites a user's natural-language question into a better semantic
search query before retrieval.

Purpose:
    Users often phrase questions informally (e.g., "What happens if I
    return a damaged product?").  The LLM rewrites this into a more
    keyword/concept-rich form ("TechCorp refund policy damaged product
    returns eligibility process") so that embedding similarity search
    finds the most relevant chunks.

Architecture Role:
    First stage of the retrieval pipeline.

Example:
    Input:  "What happens if I return a damaged product?"
    Output: "Company refund policy for damaged product returns"
"""

from __future__ import annotations

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from ai_support_agent.config.settings import (
    GROQ_API_KEY,
    LLM_MODEL_FAST,
)
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

_REWRITE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            (
                "You are a query optimiser for an enterprise knowledge-base "
                "search engine.  Given a user question, rewrite it into a "
                "concise, keyword-rich search query that will maximise "
                "semantic similarity with relevant support documents.\n"
                "Rules:\n"
                "- Output ONLY the rewritten query, nothing else.\n"
                "- Keep it under 30 words.\n"
                "- Preserve the user's intent."
            ),
        ),
        ("human", "{query}"),
    ]
)


def rewrite_query(query: str) -> str:
    """
    Use the LLM to rewrite *query* into a better search query.

    Args:
        query: Original user question.

    Returns:
        Rewritten query string optimised for semantic search.
    """
    llm = ChatGroq(
        model=LLM_MODEL_FAST,
        temperature=0.0,
        max_tokens=100,
        groq_api_key=GROQ_API_KEY,
    )
    chain = _REWRITE_PROMPT | llm
    result = chain.invoke({"query": query})
    rewritten = result.content.strip().strip('"')
    logger.info("Query rewritten: '%s' → '%s'", query, rewritten)
    return rewritten
