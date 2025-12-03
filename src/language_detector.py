from langdetect import detect, DetectorFactory
from src.utils import logger, log_error

# Ensure deterministic results
DetectorFactory.seed = 0

def detect_language(text):
    """
    Detects the language of the input text.
    Returns the ISO 639-1 language code (e.g., 'en', 'es', 'fr').
    """
    try:
        if not text or not isinstance(text, str) or not text.strip():
            return "unknown"
        
        lang = detect(text)
        logger.info(f"Detected language: {lang}")
        return lang
    except Exception as e:
        log_error("Language detection failed", e)
        return "unknown"
