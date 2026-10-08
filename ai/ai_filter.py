EMERGENCY_KEYWORDS = [
    # English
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
    "medical",
    "insulin",
    "patient",
    "hospital",
    "doctor",
    "help",

    # Common noisy/mixed-script forms from Whisper output
    "میڈکل",
    "ایسلن",
    "پیشن",
    "رسپونز",
    "مدد",
    "డాక్టర్",
    "మెడికల్",
    "ఇన్సులిన్",
    "పేషెంట్",
    "అంబులెన్స్",
]


def is_emergency(text: str) -> bool:
    """
    Basic emergency signal filter.

    Supports English and common mixed-script terms
    produced by multilingual Whisper transcription.
    """

    if not text:
        return False

    text_lower = text.lower()

    return any(keyword.lower() in text_lower for keyword in EMERGENCY_KEYWORDS)