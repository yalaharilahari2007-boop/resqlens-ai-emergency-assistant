import re
from ai.incident_dna import IncidentDNA
from ai.location_extraction import extract_location


MEDICAL_KEYWORDS = [
    "medical",
    "medcal",
    "medical shop",
    "insulin",
    "patient",
    "doctor",
    "hospital",
    "ambulance",
    "medikal",
    "medcl",
    "اینسلن",
    "اینسولین",
    "میڈکل",
    "میدکل",
    "پیشن",
    "پیشنٹ",
    "ڈاکٹر",
    "ہسپتال",
]

ELDERLY_KEYWORDS = [
    "elderly",
    "elder",
    "old",
    "eldli",
    "eldly",
    "old person",
    "ایلدلی",
    "ایلڈلی",
    "بوڑھا",
    "بوڑھی",
]

FIRE_KEYWORDS = [
    "fire",
    "flame",
    "smoke",
]

ACCIDENT_KEYWORDS = [
    "accident",
    "crash",
    "collision",
]


def contains_any(text: str, keywords: list[str]) -> bool:
    text_lower = text.lower()
    return any(keyword.lower() in text_lower for keyword in keywords)

NUMBER_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
}


def extract_people_affected(text: str) -> int | None:
    """
    Extract an explicitly mentioned number of affected people.

    Returns None when the transcript does not provide
    enough evidence instead of guessing.
    """

    if not text:
        return None

    text_lower = text.lower()

    patterns = [
        r"\b(\d+)\s+(?:people|persons|person|patients|patient|victims|victim|injured|trapped)\b",
        r"\b(?:people|persons|patients|victims)\s*[:\-]?\s*(\d+)\b",
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s+"
        r"(?:people|persons|person|patients|patient|victims|victim|injured|trapped)\b",
    ]

    for pattern in patterns:
        match = re.search(pattern, text_lower)

        if not match:
            continue

        value = match.group(1)

        if value.isdigit():
            return int(value)

        if value in NUMBER_WORDS:
            return NUMBER_WORDS[value]

    return None

def extract_incident(
    text: str,
    source: str,
    timestamp: str,
    latitude: float | None = None,
    longitude: float | None = None,
    location_hint: str | None = None,
) -> IncidentDNA:
    """
    Convert a noisy emergency signal into structured Incident DNA.

    Location priority:
    1. Structured dataset location
    2. Transcript-based location extraction

    Coordinates are never invented.
    """

    if not text:
        return IncidentDNA(
            incident_type="unknown",
            location=location_hint,
            latitude=latitude,
            longitude=longitude,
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

    # Prefer trusted structured metadata when available.
    location = location_hint

    # Fall back to transcript-based extraction.
    if not location:
        location = extract_location(text)

    # Determine emergency type.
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

    # Determine vulnerability.
    vulnerability = None

    if contains_any(text, ELDERLY_KEYWORDS):
        vulnerability = "elderly person"

    elif contains_any(text, MEDICAL_KEYWORDS):
        vulnerability = "medically vulnerable"

    urgency = "high"
    severity = "high"

    return IncidentDNA(
        incident_type=incident_type,
        location=location,
        latitude=latitude,
        longitude=longitude,
        people_affected=extract_people_affected(text),
        vulnerability=vulnerability,
        urgency=urgency,
        severity=severity,
        primary_resource=primary_resource,
        evidence=text,
        confidence=0.80,
        source=source,
        timestamp=timestamp,
    )