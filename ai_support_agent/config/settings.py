"""
settings.py
-----------
Central configuration for the AI Customer Support Agent.

Purpose:
    Stores all configurable parameters in one place — API keys, model names,
    chunk sizes, retrieval parameters, and file paths.  Every other module
    imports from here rather than hard-coding values.

Architecture Role:
    Single source of truth for tuneable settings.  Makes it trivial to swap
    models, change chunk sizes, or point to a different vector store without
    touching business logic.
"""

import os
from pathlib import Path

# ---------------------------------------------------------------------------
# PROJECT PATHS
# ---------------------------------------------------------------------------
# Root of the ai_support_agent package
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DOCUMENTS_DIR = DATA_DIR / "documents"
VECTORSTORE_DIR = BASE_DIR / "vectorstore"

# ---------------------------------------------------------------------------
# GROQ CONFIGURATION  (free tier — no billing required)
# ---------------------------------------------------------------------------
# Get a free key at https://console.groq.com/keys
# Set GROQ_API_KEY environment variable before running
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Embedding model — free local model via HuggingFace sentence-transformers.
# all-MiniLM-L6-v2 is a lightweight, high-quality model that runs locally
# at zero cost.  Groq key is only needed for chat/LLM responses.
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
EMBEDDING_DIMENSIONS = 384  # output dimensions for all-MiniLM-L6-v2

# Chat / completion model for answer generation and query rewriting.
# Llama 3 70B on Groq is free and very fast.
LLM_MODEL = "llama-3.3-70b-versatile"
LLM_MODEL_FAST = "llama-3.1-8b-instant"   # Lightweight model for utility tasks
LLM_TEMPERATURE = 0.1          # Low temperature for factual answers.
LLM_MAX_TOKENS = 1024          # Max tokens in a single answer.

# ---------------------------------------------------------------------------
# DOCUMENT INGESTION
# ---------------------------------------------------------------------------
# RecursiveCharacterTextSplitter settings.
# chunk_size = 800:   Big enough to preserve paragraph-level context,
#                     small enough for precise retrieval.
# chunk_overlap = 150: Ensures sentences near chunk boundaries aren't lost.
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

# ---------------------------------------------------------------------------
# VECTOR STORE (ChromaDB)
# ---------------------------------------------------------------------------
CHROMA_COLLECTION_NAME = "techcorp_kb"

# ---------------------------------------------------------------------------
# RETRIEVAL PIPELINE
# ---------------------------------------------------------------------------
# Number of chunks returned by each retrieval step.
TOP_K_RETRIEVAL = 6           # Initial broad retrieval
TOP_K_RERANK = 3              # After reranking
TOP_K_FINAL = 3               # After context compression – sent to LLM

# Multi-query: how many variant queries to generate.
MULTI_QUERY_COUNT = 1

# ---------------------------------------------------------------------------
# QUERY CLASSIFICATION CATEGORIES
# ---------------------------------------------------------------------------
QUERY_CATEGORIES = [
    "Refund Policy",
    "Shipping",
    "Warranty",
    "Product Support",
    "Account Issues",
    "Technical Support",
    "Subscription & Billing",
    "General FAQ",
]

# Map each category to the document sources it should prefer.
CATEGORY_SOURCE_MAP: dict[str, list[str]] = {
    "Refund Policy": ["refund_policy.txt"],
    "Shipping": ["shipping_policy.txt"],
    "Warranty": ["warranty_policy.txt"],
    "Product Support": [
        "product_manual_smartphone.txt",
        "product_manual_laptop.txt",
    ],
    "Account Issues": ["account_management_guide.txt"],
    "Technical Support": [
        "troubleshooting_guide.txt",
        "product_manual_smartphone.txt",
        "product_manual_laptop.txt",
    ],
    "Subscription & Billing": ["subscription_billing_policy.txt"],
    "General FAQ": ["faq_support_guide.txt"],
}
