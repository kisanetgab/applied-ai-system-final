# src/logger.py
import os
import logging
from datetime import datetime

def setup_logger() -> logging.Logger:
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/interactions.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger("music_rag")

logger = setup_logger()

def log_interaction(user_prefs: dict, retrieved_count: int, response_preview: str):
    logger.info(f"User prefs: {user_prefs}")
    logger.info(f"Retrieved {retrieved_count} songs")
    logger.info(f"Claude response preview: {response_preview[:100]}")