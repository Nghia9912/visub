from langdetect import detect

def detect_language(text: str) -> str:
    """
    Auto detect language from raw text.
    Returns 2-letter language code (e.g., 'en', 'es', 'ko').
    """
    try:
        return detect(text)
    except Exception:
        # Fallback to English if not enough context
        return "en"
