"""
logger.py
---------
Centralized logging configuration for the AI Customer Support Agent.

Purpose:
    Provides a pre-configured logger used across all modules so that
    every component writes structured, consistent log output.

Architecture Role:
    Utility layer — imported by every module for debug, info, warning,
    and error messages.  Logs go to both console and a rotating file.
"""

import logging
import sys
from pathlib import Path

# Place log files next to the package root
_LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
_LOG_DIR.mkdir(exist_ok=True)
_LOG_FILE = _LOG_DIR / "agent.log"


def get_logger(name: str = "ai_support_agent") -> logging.Logger:
    """
    Return a named logger with console + file handlers attached.

    Args:
        name: Logical name for the logger (typically __name__).

    Returns:
        Configured ``logging.Logger`` instance.
    """
    logger = logging.getLogger(name)

    # Avoid adding duplicate handlers on repeated calls
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console handler — INFO level
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler — DEBUG level (captures everything)
    file_handler = logging.FileHandler(_LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
