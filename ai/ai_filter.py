EMERGENCY_KEYWORDS = [
    "fire",
    "accident",
    "injured",
    "injury",
    "trapped",
    "emergency",
    "flood",
    "earthquake",
    "collapse",
    "explosion",
    "rescue",
    "ambulance",
    "unconscious",
    "missing",
    "drowning",
]


def is_emergency(text: str) -> bool:
    """
    Basic emergency signal filter.

    Returns True if the text contains at least one
    emergency-related keyword.
    """
    if not text:
        return False

    text_lower = text.lower()

    return any(keyword in text_lower for keyword in EMERGENCY_KEYWORDS)