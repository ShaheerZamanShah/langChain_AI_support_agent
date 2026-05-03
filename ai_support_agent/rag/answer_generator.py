"""
answer_generator.py
-------------------
Generates a grounded, cited answer using the LLM and retrieved context.

Purpose:
    Takes the compressed context documents and produces a professional
    customer-support answer.  The prompt template strictly instructs the
    LLM to:
      • Only use information from the provided documents.
      • Refuse to hallucinate or speculate.
      • Structure the answer with clear sections when appropriate.
      • Cite sources inline.

Architecture Role:
    Responsible for the final LLM call in the RAG pipeline.  Receives
    documents from the retrieval system and returns a formatted answer
    string.

Prompt design rationale:
    - **System message** establishes the assistant persona and rules.
    - **Context block** injects the retrieved chunks verbatim so the LLM
      can quote / paraphrase from them.
    - **User query** is placed last following the LangChain convention so
      the model answers that specific question.
    - Temperature is kept very low (0.1) to maximise factuality.
"""

from __future__ import annotations

from typing import List

from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from ai_support_agent.config.settings import (
    GROQ_API_KEY,
    LLM_MODEL,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
)
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

_ANSWER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            (
                "You are a professional customer support assistant for "
                "TechNova.  Your role is to provide accurate, helpful, "
                "and well-structured answers to customer questions.\n\n"
                "RULES — follow these strictly:\n"
                "1. Answer ONLY using the information in the provided context "
                "documents below.  Do NOT use prior knowledge.\n"
                "2. If the context does not contain enough information to "
                "answer, say so clearly and suggest the customer contact "
                "TechNova Support.\n"
                "3. Structure longer answers with bullet points or numbered "
                "steps for readability.\n"
                "4. Be concise but thorough.\n"
                "5. Use a professional and friendly tone.\n"
                "6. Do NOT invent policies, prices, or procedures that are "
                "not in the context.\n\n"
                "CONTEXT DOCUMENTS:\n"
                "---\n"
                "{context}\n"
                "---"
            ),
        ),
        ("human", "{query}"),
    ]
)


def _build_context_block(documents: List[Document]) -> str:
    """Assemble the context string injected into the prompt."""
    parts = []
    for i, doc in enumerate(documents, 1):
        source = doc.metadata.get("source", "unknown")
        parts.append(f"[Document {i} — {source}]\n{doc.page_content}")
    return "\n\n".join(parts)


def generate_answer(
    query: str,
    documents: List[Document],
) -> str:
    """
    Generate a grounded answer for *query* using *documents* as context.

    Args:
        query:     Original user question.
        documents: Final compressed/reranked documents.

    Returns:
        The LLM's answer string.
    """
    if not documents:
        return (
            "I'm sorry, I couldn't find relevant information in our knowledge "
            "base to answer your question.  Please contact TechNova Support "
            "for further assistance."
        )

    context = _build_context_block(documents)

    llm = ChatGroq(
        model=LLM_MODEL,
        temperature=LLM_TEMPERATURE,
        max_tokens=LLM_MAX_TOKENS,
        groq_api_key=GROQ_API_KEY,
    )

    chain = _ANSWER_PROMPT | llm
    result = chain.invoke({"context": context, "query": query})
    answer = result.content.strip()

    logger.info("Answer generated (%d chars) for: %s", len(answer), query[:80])
    return answer
