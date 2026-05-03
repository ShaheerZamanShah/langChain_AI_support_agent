"""
document_loader.py
------------------
Loads raw documents from disk and attaches metadata.

Purpose:
    Reads .txt (and optionally .pdf) files from the knowledge-base
    directory, wraps each in a LangChain ``Document`` with rich metadata
    (source filename, category tag, ingestion timestamp).

Architecture Role:
    First stage of the ingestion pipeline.  Downstream stages
    (splitting → embedding → indexing) all operate on the ``Document``
    objects this module produces.

Key design decisions:
    • We use LangChain's ``TextLoader`` for .txt and ``PyPDFLoader``
      for .pdf so the system can grow to accept real PDFs later.
    • Each document gets a ``source`` and ``category`` metadata field.
      The category is derived from the filename and used later for
      query routing / metadata filtering in ChromaDB.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader

from ai_support_agent.config.settings import DOCUMENTS_DIR
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)

# Maps filename patterns → category label used in routing.
_CATEGORY_MAP: dict[str, str] = {
    "refund_policy": "Refund Policy",
    "shipping_policy": "Shipping",
    "warranty_policy": "Warranty",
    "product_manual_smartphone": "Product Support",
    "product_manual_laptop": "Product Support",
    "troubleshooting_guide": "Technical Support",
    "account_management_guide": "Account Issues",
    "faq_support_guide": "General FAQ",
    "enterprise_support_policy": "Enterprise Support",
    "subscription_billing_policy": "Subscription & Billing",
}


def _infer_category(filename: str) -> str:
    """Derive a category tag from the filename stem."""
    stem = Path(filename).stem.lower()
    for pattern, category in _CATEGORY_MAP.items():
        if pattern in stem:
            return category
    return "General"


def load_documents(directory: str | Path | None = None) -> List[Document]:
    """
    Load all supported documents from *directory* (defaults to
    ``config.settings.DOCUMENTS_DIR``).

    Each ``Document`` receives metadata:
        - source:    original filename
        - category:  inferred topic category
        - ingested:  ISO-8601 timestamp

    Returns:
        List of LangChain Document objects.
    """
    directory = Path(directory) if directory else DOCUMENTS_DIR

    if not directory.exists():
        logger.warning("Documents directory does not exist: %s", directory)
        return []

    documents: List[Document] = []
    timestamp = datetime.now(timezone.utc).isoformat()

    for filepath in sorted(directory.iterdir()):
        if filepath.suffix.lower() not in (".txt", ".pdf"):
            continue

        logger.info("Loading %s", filepath.name)
        try:
            if filepath.suffix.lower() == ".txt":
                loader = TextLoader(str(filepath), encoding="utf-8")
            else:
                # PyPDFLoader is available if pypdf is installed.
                from langchain_community.document_loaders import PyPDFLoader
                loader = PyPDFLoader(str(filepath))

            raw_docs = loader.load()

            # Enrich metadata
            category = _infer_category(filepath.name)
            for doc in raw_docs:
                doc.metadata.update(
                    {
                        "source": filepath.name,
                        "category": category,
                        "ingested": timestamp,
                    }
                )
            documents.extend(raw_docs)
        except Exception:
            logger.exception("Failed to load %s", filepath.name)

    logger.info("Loaded %d document(s) from %s", len(documents), directory)
    return documents
