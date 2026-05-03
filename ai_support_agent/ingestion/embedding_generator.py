"""
embedding_generator.py
----------------------
Creates a **free, local** HuggingFace embedding function for the vector store.

Purpose:
    Wraps a sentence-transformers model behind a LangChain ``Embeddings``
    object that can be shared between ingestion and retrieval — with
    **zero API cost**.

Architecture Role:
    Third stage of the ingestion pipeline and also used at query time.

Why embeddings?
    Embeddings convert text into high-dimensional numeric vectors.
    Semantically similar texts produce vectors that are close together
    in this space, enabling *semantic search*: even if the user's words
    differ from the document's wording, we can still find relevant
    chunks by comparing vector distances (cosine similarity).

Why all-MiniLM-L6-v2?
    • Runs 100 % locally — no API key or billing required.
    • 384-dimensional vectors; fast inference even on CPU.
    • Excellent quality for retrieval tasks (trained on 1B+ sentence pairs).
    • OpenAI key is only needed for the chat / LLM layer.
"""

from __future__ import annotations

from langchain_huggingface import HuggingFaceEmbeddings

from ai_support_agent.config.settings import EMBEDDING_MODEL
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

# Module-level singleton so we don't recreate the client on every call.
_embeddings_instance: HuggingFaceEmbeddings | None = None


def get_embeddings() -> HuggingFaceEmbeddings:
    """
    Return a cached ``HuggingFaceEmbeddings`` instance configured from settings.

    The model is downloaded once on first use (~80 MB) and cached locally.
    No API key is required.
    """
    global _embeddings_instance

    if _embeddings_instance is not None:
        return _embeddings_instance

    _embeddings_instance = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    logger.info("Initialized local HuggingFace embeddings (model=%s)", EMBEDDING_MODEL)
    return _embeddings_instance
