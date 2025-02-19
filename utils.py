def truncate_text(text: str, max_chars: int = 1500) -> str:
    """
    Safely truncate a text block to max_chars characters.
    """
    if not text:
        return ""
    if len(text) <= max_chars:
        return text
    return text[:max_chars]


def is_error_message(text: str) -> bool:
    """
    Basic helper to check if a string looks like an error message.
    """
    if not text:
        return True
    return text.startswith("Error")
