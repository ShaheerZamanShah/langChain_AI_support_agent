"""
context_filter.py
-----------------
Compresses and filters retrieved context before sending to the LLM.

Purpose:
    Even after reranking, some passages may contain large sections that
    are irrelevant to the specific question.  This module extracts only
    the most relevant sentences/paragraphs from each document, reducing
    token usage and improving answer quality.

Architecture Role:
    Final filtering step before answer generation.  Ensures the LLM
    prompt stays within a reasonable token budget.

Approach:
    We use the LLM to extract the 2-3 most relevant sentences from
    each chunk, then assemble a compressed context string.
"""

from __future__ import annotations

from typing import List

from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from ai_support_agent.config.settings import (
    GROQ_API_KEY,
    LLM_MODEL_FAST,
    TOP_K_FINAL,
)
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

_COMPRESS_BATCH_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            (
                "You are a context compression engine.  Given a user query "
                "and several numbered passages, extract ONLY the sentences "
                "from each passage that are directly relevant to the query.\n"
                "Rules:\n"
                "- For each passage, output the relevant text verbatim.\n"
                "- Prefix each output with [Passage N] on its own line.\n"
                "- If a passage is entirely irrelevant, output [Passage N] SKIP.\n"
                "- Be concise.\n\n"
                "Example output:\n"
                "[Passage 1]\nRelevant sentences from passage 1.\n"
                "[Passage 2] SKIP\n"
                "[Passage 3]\nRelevant sentences from passage 3."
            ),
        ),
        (
            "human",
            "Query: {query}\n\n{passages}",
        ),
    ]
)


def compress_context(
    query: str,
    documents: List[Document],
    top_k: int = TOP_K_FINAL,
) -> List[Document]:
    """
    Compress documents to query-relevant portions in a **single** LLM call.
    """
    if not documents:
        return []

    docs_to_process = documents[:top_k + 1]

    passages_block = "\n\n".join(
        f"[Passage {i+1}]\n{doc.page_content}"
        for i, doc in enumerate(docs_to_process)
    )

    llm = ChatGroq(
        model=LLM_MODEL_FAST,
        temperature=0.0,
        max_tokens=800,
        groq_api_key=GROQ_API_KEY,
    )

    try:
        result = llm.invoke(
            _COMPRESS_BATCH_PROMPT.format_messages(
                query=query, passages=passages_block
            )
        )
        import re
        # Parse [Passage N] blocks from the LLM output
        raw = result.content.strip()
        # Split on [Passage N] markers
        sections = re.split(r'\[Passage\s+\d+\]', raw)
        compressed: List[Document] = []
        # sections[0] is text before the first marker (usually empty)
        for i, section in enumerate(sections[1:]):  # skip pre-marker text
            text = section.strip()
            if not text or text.upper() == "SKIP" or i >= len(docs_to_process):
                continue
            compressed.append(
                Document(page_content=text, metadata=docs_to_process[i].metadata)
            )
            if len(compressed) >= top_k:
                break
    except Exception:
        logger.warning("Batch compression failed — keeping originals.", exc_info=True)
        compressed = docs_to_process[:top_k]

    logger.info(
        "Context compression: %d input → %d output documents",
        len(documents),
        len(compressed),
    )
    return compressed
