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
    "medicine",
    "medication",
    "insulin",
    "patient",
    "hospital",
    "doctor",
    "help",

    # Common Whisper variations / misspellings
    "medcal",
    "medikal",
    "medcl",
    "medic",
    "inslen",
    "inslin",
    "insln",
    "peshent",
    "pation",
    "ambulnce",
    "responz",
    "responce",
    "emergncy",

    # Urdu / mixed-script Whisper output
    "میڈکل",
    "میدکل",
    "میڈیکل",
    "اینسلن",
    "اینسولین",
    "پیشن",
    "پیشنٹ",
    "ڈاکٹر",
    "ہسپتال",
    "مدد",
    "رسپونز",

    # Telugu / mixed-script Whisper output
    "డాక్టర్",
    "మెడికల్",
    "ఇన్సులిన్",
    "పేషెంట్",
    "అంబులెన్స్",
]


def normalize_text(text: str) -> str:
    """
    Normalize noisy Whisper output before keyword matching.
    """

    if not text:
        return ""

    text = text.lower()

    punctuation = ",.!?;:()-_/\\"

    for char in punctuation:
        text = text.replace(char, " ")

    return " ".join(text.split())


def is_emergency(text: str) -> bool:
    """
    Determine whether a signal contains evidence of an emergency.

    This is a lightweight first-stage filter.
    Detailed incident classification happens in extraction.py.
    """

    normalized_text = normalize_text(text)

    if not normalized_text:
        return False

    return any(
        keyword.lower() in normalized_text
        for keyword in EMERGENCY_KEYWORDS
    )