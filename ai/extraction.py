from ai.incident_dna import IncidentDNA


MEDICAL_KEYWORDS = [
    "medical",
    "doctor",
    "hospital",
    "insulin",
    "patient",
    "میڈکل",
    "میڈیکل",
    "انسلن",
    "ایسلن",
    "پیشن",
    "ڈاکٹر",
    "ہسپتال",
    "మెడికల్",
    "ఇన్సులిన్",
    "పేషెంట్",
]

ELDERLY_KEYWORDS = [
    "elderly",
    "elder",
    "old",
    "eldli",
    "eldly",
    "ایلڈلی",
    "بوڑھا",
    "بوڑھی",
    "పెద్దవారు",
]

FIRE_KEYWORDS = [
    "fire",
    "flame",
    "smoke",
]

ACCIDENT_KEYWORDS = [
    "accident",
    "crash",
]


def contains_any(text: str, keywords: list[str]) -> bool:
    return any(keyword.lower() in text.lower() for keyword in keywords)


def extract_incident(text: str, source: str, timestamp: str) -> IncidentDNA:
    """
    Convert an emergency transcript into structured Incident DNA.

    Works locally without a paid API.
    Supports noisy multilingual Whisper transcripts.
    """

    if not text:
        return IncidentDNA(
            incident_type="unknown",
            location=None,
            latitude=None,
            longitude=None,
            people_affected=None,
            vulnerability=None,
            urgency="unknown",
            severity="unknown",
            primary_resource=None,
            evidence=text,
            confidence=0.0,
            source=source,
            timestamp=timestamp,
        )

    # Determine emergency type
    if contains_any(text, MEDICAL_KEYWORDS):
        incident_type = "medical emergency"
        primary_resource = "medical assistance / ambulance"
    elif contains_any(text, FIRE_KEYWORDS):
        incident_type = "fire"
        primary_resource = "fire and rescue"
    elif contains_any(text, ACCIDENT_KEYWORDS):
        incident_type = "accident"
        primary_resource = "ambulance / rescue"
    else:
        incident_type = "emergency"
        primary_resource = "emergency response"

    # Determine vulnerability
    vulnerability = None

    if contains_any(text, ELDERLY_KEYWORDS):
        vulnerability = "elderly person"
    elif contains_any(text, MEDICAL_KEYWORDS):
        vulnerability = "medically vulnerable"

    # Medical emergencies in this pipeline are treated as high priority.
    urgency = "high"
    severity = "high"

    return IncidentDNA(
        incident_type=incident_type,
        location=None,
        latitude=None,
        longitude=None,
        people_affected=1,
        vulnerability=vulnerability,
        urgency=urgency,
        severity=severity,
        primary_resource=primary_resource,
        evidence=text,
        confidence=0.80,
        source=source,
        timestamp=timestamp,
    )