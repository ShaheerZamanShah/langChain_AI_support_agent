"""
query_classifier.py
-------------------
Classifies a user query into one of the predefined support categories.

Purpose:
    Assigns a category label (e.g., "Refund Policy", "Shipping",
    "Technical Support") to each incoming query.  The label is used by
    the query router to restrict retrieval to the most relevant subset
    of documents.

Architecture Role:
    Second stage of the retrieval pipeline — runs after query rewriting
    and before routing.

Categories (from settings):
    Refund Policy | Shipping | Warranty | Product Support |
    Account Issues | Technical Support | Subscription & Billing |
    General FAQ
"""

from __future__ import annotations

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from ai_support_agent.config.settings import (
    GROQ_API_KEY,
    LLM_MODEL_FAST,
    QUERY_CATEGORIES,
)
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

_CATEGORIES_STR = "\n".join(f"- {c}" for c in QUERY_CATEGORIES)

_CLASSIFY_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            (
                "You are a query classifier for an enterprise customer support "
                "system.  Given a user question, classify it into exactly ONE "
                "of the following categories:\n"
                f"{_CATEGORIES_STR}\n\n"
                "Rules:\n"
                "- Output ONLY the category name, nothing else.\n"
                "- If the query could belong to multiple categories, choose the "
                "most specific one.\n"
                "- If unsure, output 'General FAQ'."
            ),
        ),
        ("human", "{query}"),
    ]
)


# Keyword map for instant (no-LLM) classification.
_KEYWORD_MAP: dict[str, list[str]] = {
    "Refund Policy": ["refund", "return", "money back", "exchange", "reimburse"],
    "Shipping": ["shipping", "delivery", "deliver", "ship", "track", "tracking", "courier"],
    "Warranty": ["warranty", "guarantee", "coverage", "defect", "repair", "replacement"],
    "Product Support": ["product", "phone", "smartphone", "setup", "feature", "spec"],
    "Account Issues": ["account", "login", "password", "profile", "sign in", "register"],
    "Technical Support": ["error", "bug", "crash", "fix", "troubleshoot", "not working",
                          "broken", "screen", "battery", "slow", "freeze", "flicker",
                          "overheat", "won't turn on", "restart", "laptop", "issue", "problem"],
    "Subscription & Billing": ["subscription", "billing", "cancel", "payment", "plan",
                                "charge", "invoice", "renew", "upgrade"],
}


def keyword_classify(query: str) -> str:
    """
    Classify *query* using keyword matching — instant, no LLM call.
    """
    q = query.lower()
    best, best_score = "General FAQ", 0
    for category, keywords in _KEYWORD_MAP.items():
        score = sum(1 for kw in keywords if kw in q)
        if score > best_score:
            best_score = score
            best = category
    logger.info("Query keyword-classified as: %s (score=%d)", best, best_score)
    return best


def classify_query(query: str) -> str:
    """
    Classify *query* into one of the predefined support categories.

    Args:
        query: User question (original or rewritten).

    Returns:
        Category name string.
    """
    llm = ChatGroq(
        model=LLM_MODEL_FAST,
        temperature=0.0,
        max_tokens=30,
        groq_api_key=GROQ_API_KEY,
    )
    chain = _CLASSIFY_PROMPT | llm
    result = chain.invoke({"query": query})
    category = result.content.strip()

    # Normalise — fall back to General FAQ if LLM returns something unexpected.
    if category not in QUERY_CATEGORIES:
        logger.warning("Unexpected category '%s', defaulting to General FAQ", category)
        category = "General FAQ"

    logger.info("Query classified as: %s", category)
    return category
