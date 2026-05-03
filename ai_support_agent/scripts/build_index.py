"""
build_index.py
--------------
End-to-end script that (re-)builds the vector index.

Usage:
    python -m ai_support_agent.scripts.build_index

Steps executed:
    1. Generate synthetic documents (if missing).
    2. Load documents from disk.
    3. Split into chunks.
    4. Embed and index into ChromaDB.
"""

import sys
from pathlib import Path

# Ensure package root is importable when invoked directly.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from ai_support_agent.config.settings import DOCUMENTS_DIR
from ai_support_agent.ingestion.document_loader import load_documents
from ai_support_agent.ingestion.text_splitter import split_documents
from ai_support_agent.ingestion.vector_indexer import build_vectorstore
from ai_support_agent.scripts.generate_fake_documents import generate_documents
from ai_support_agent.utils.logger import get_logger

logger = get_logger(__name__)


def main() -> None:
    # Step 1 — ensure documents exist
    if not DOCUMENTS_DIR.exists() or not any(DOCUMENTS_DIR.iterdir()):
        logger.info("Generating synthetic enterprise documents …")
        generate_documents(str(DOCUMENTS_DIR))
    else:
        logger.info("Documents directory already populated — skipping generation.")

    # Step 2 — load
    documents = load_documents()
    if not documents:
        logger.error("No documents loaded — aborting.")
        sys.exit(1)

    # Step 3 — split
    chunks = split_documents(documents)

    # Step 4 — embed & index
    build_vectorstore(chunks)

    logger.info("✅ Index build complete.")


if __name__ == "__main__":
    main()
