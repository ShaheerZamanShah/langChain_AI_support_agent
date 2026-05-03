"""
vector_indexer.py
-----------------
Creates and persists a ChromaDB collection from embedded chunks.

Purpose:
    Takes chunked documents, embeds them, and stores them in a persistent
    ChromaDB vector store on disk.  Also exposes a helper to load the
    store at query time.

Architecture Role:
    Final stage of the ingestion pipeline.  At query time the retrieval
    layer calls ``load_vectorstore()`` to open the same collection.

ChromaDB design notes:
    • **Persistence** — the ``persist_directory`` parameter tells Chroma
      to write its data to a local folder so the index survives restarts.
    • **Metadata filtering** — each chunk carries a ``category`` field.
      The retriever can filter by category at query time for routed
      retrieval (e.g., only search "Refund Policy" chunks).
    • **Stable IDs** — we derive chunk IDs from a hash of their content
      so re-ingesting identical text doesn't create duplicates.
"""

from __future__ import annotations

from typing import List

from langchain_core.documents import Document
from langchain_chroma import Chroma

from ai_support_agent.config.settings import (
    VECTORSTORE_DIR,
    CHROMA_COLLECTION_NAME,
)
from ai_support_agent.ingestion.embedding_generator import get_embeddings
from ai_support_agent.utils.helpers import stable_hash
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


def build_vectorstore(chunks: List[Document]) -> Chroma:
    """
    Embed *chunks* and persist them into a ChromaDB collection.

    Each chunk is given a deterministic ID so that re-running ingestion
    with identical content is idempotent.

    Args:
        chunks: Chunked Document objects (with metadata).

    Returns:
        The populated ``Chroma`` vector store instance.
    """
    embeddings = get_embeddings()

    # Deterministic IDs to avoid duplicates on re-ingestion.
    ids = [stable_hash(c.page_content) for c in chunks]

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        ids=ids,
        collection_name=CHROMA_COLLECTION_NAME,
        persist_directory=str(VECTORSTORE_DIR),
    )

    logger.info(
        "Built vector store with %d chunks → %s",
        len(chunks),
        VECTORSTORE_DIR,
    )
    return vectorstore


def load_vectorstore() -> Chroma:
    """
    Open an existing persisted ChromaDB vector store for retrieval.

    Returns:
        A ``Chroma`` instance backed by the on-disk collection.
    """
    embeddings = get_embeddings()
    vectorstore = Chroma(
        collection_name=CHROMA_COLLECTION_NAME,
        persist_directory=str(VECTORSTORE_DIR),
        embedding_function=embeddings,
    )
    logger.info("Loaded vector store from %s", VECTORSTORE_DIR)
    return vectorstore
