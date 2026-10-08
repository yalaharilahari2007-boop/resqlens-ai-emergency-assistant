import re

from ai.incident_dna import IncidentDNA
from ai.location_extraction import extract_location


# ============================================================
# KEYWORDS
# ============================================================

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
    "medicine",
    "medication",
    "heart attack",
    "stroke",
    "breathing",
    "breathless",
    "unconscious",
    "اینسلن",
    "اینسولین",
    "میڈکل",
    "میدکل",
    "پیشن",
    "پیشنٹ",
    "ڈاکٹر",
    "ہسپتال",
]

FIRE_KEYWORDS = [
    "fire",
    "flame",
    "flames",
    "smoke",
    "burning",
    "burn",
    "blaze",
]

ACCIDENT_KEYWORDS = [
    "accident",
    "crash",
    "collision",
    "vehicle accident",
    "car accident",
    "bike accident",
    "road accident",
    "hit by car",
    "hit by vehicle",
]

FLOOD_KEYWORDS = [
    "flood",
    "flooding",
    "water level",
    "rising water",
    "water entered",
    "submerged",
]

EARTHQUAKE_KEYWORDS = [
    "earthquake",
    "earth quake",
    "tremor",
    "shaking",
    "ground shaking",
]

COLLAPSE_KEYWORDS = [
    "building collapse",
    "house collapse",
    "roof collapse",
    "wall collapse",
    "collapsed building",
    "collapse",
]

EXPLOSION_KEYWORDS = [
    "explosion",
    "exploded",
    "blast",
    "bomb blast",
]

MISSING_PERSON_KEYWORDS = [
    "missing person",
    "missing child",
    "missing",
    "lost child",
    "cannot find",
    "can't find",
]

DROWNING_KEYWORDS = [
    "drowning",
    "drowned",
    "drowning person",
    "fallen into water",
    "fell into water",
]

RESCUE_KEYWORDS = [
    "rescue",
    "rescued",
    "rescue team",
    "trapped",
    "trapped inside",
    "stuck",
    "cannot escape",
    "can't escape",
]

ELDERLY_KEYWORDS = [
    "elderly",
    "elder",
    "old person",
    "old man",
    "old woman",
    "old",
    "eldli",
    "eldly",
    "ایلدلی",
    "ایلڈلی",
    "بوڑھا",
    "بوڑھی",
]

CHILD_KEYWORDS = [
    "child",
    "children",
    "kid",
    "baby",
    "infant",
    "boy",
    "girl",
]

CRITICAL_KEYWORDS = [
    "unconscious",
    "not breathing",
    "cannot breathe",
    "can't breathe",
    "severe bleeding",
    "heavy bleeding",
    "critical",
    "drowning",
    "collapsed",
    "trapped",
    "burning",
    "explosion",
    "blast",
]

HIGH_URGENCY_KEYWORDS = [
    "injured",
    "injury",
    "fire",
    "accident",
    "ambulance",
    "rescue",
    "insulin",
    "medical",
    "flood",
    "earthquake",
    "collapse",
    "missing",
]


# ============================================================
# NUMBER WORDS
# ============================================================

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
    "eleven": 11,
    "twelve": 12,
    "thirteen": 13,
    "fourteen": 14,
    "fifteen": 15,
    "sixteen": 16,
    "seventeen": 17,
    "eighteen": 18,
    "nineteen": 19,
    "twenty": 20,
}


# ============================================================
# HELPERS
# ============================================================

def contains_any(text: str, keywords: list[str]) -> bool:
    text_lower = text.lower()

    return any(
        keyword.lower() in text_lower
        for keyword in keywords
    )


# ============================================================
# PEOPLE AFFECTED
# ============================================================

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
        r"\b(\d+)\s+"
        r"(?:people|persons|person|patients|patient|victims|victim|"
        r"injured|trapped|children|child)\b",

        r"\b(?:people|persons|patients|victims|children)"
        r"\s*[:\-]?\s*(\d+)\b",

        r"\b(one|two|three|four|five|six|seven|eight|nine|ten|"
        r"eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
        r"seventeen|eighteen|nineteen|twenty)\s+"
        r"(?:people|persons|person|patients|patient|victims|victim|"
        r"injured|trapped|children|child)\b",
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


# ============================================================
# INCIDENT TYPE
# ============================================================

def detect_incident_type(
    text: str,
) -> tuple[str, str, str]:
    """
    Determine:
        1. Incident type
        2. Primary response resource
        3. Classification reason

    More specific emergency types are checked before
    broader categories.
    """

    if contains_any(text, DROWNING_KEYWORDS):
        return (
            "drowning",
            "water rescue / ambulance",
            "Signal contains drowning-related evidence.",
        )

    if contains_any(text, EXPLOSION_KEYWORDS):
        return (
            "explosion",
            "fire and rescue",
            "Signal contains explosion or blast-related evidence.",
        )

    if contains_any(text, COLLAPSE_KEYWORDS):
        return (
            "building collapse",
            "search and rescue",
            "Signal contains building-collapse evidence.",
        )

    if contains_any(text, FIRE_KEYWORDS):
        return (
            "fire",
            "fire and rescue",
            "Signal contains fire, flame, smoke, or burning evidence.",
        )

    if contains_any(text, FLOOD_KEYWORDS):
        return (
            "flood",
            "flood rescue",
            "Signal contains flooding or rising-water evidence.",
        )

    if contains_any(text, EARTHQUAKE_KEYWORDS):
        return (
            "earthquake",
            "disaster response",
            "Signal contains earthquake or ground-shaking evidence.",
        )

    if contains_any(text, ACCIDENT_KEYWORDS):
        return (
            "accident",
            "ambulance / rescue",
            "Signal contains accident, crash, or collision evidence.",
        )

    if contains_any(text, MISSING_PERSON_KEYWORDS):
        return (
            "missing person",
            "search and rescue",
            "Signal contains missing-person evidence.",
        )

    if contains_any(text, MEDICAL_KEYWORDS):
        return (
            "medical emergency",
            "medical assistance / ambulance",
            "Signal contains medical-emergency evidence.",
        )

    if contains_any(text, RESCUE_KEYWORDS):
        return (
            "rescue emergency",
            "search and rescue",
            "Signal contains rescue, trapped, or stuck-person evidence.",
        )

    return (
        "emergency",
        "emergency response",
        "Signal indicates an emergency but no specific type was identified.",
    )


# ============================================================
# VULNERABILITY
# ============================================================

def detect_vulnerability(text: str) -> str | None:
    """
    Identify vulnerability only when there is evidence.
    """

    if contains_any(text, ELDERLY_KEYWORDS):
        return "elderly person"

    if contains_any(text, CHILD_KEYWORDS):
        return "child"

    if contains_any(text, MEDICAL_KEYWORDS):
        return "medically vulnerable"

    if contains_any(text, DROWNING_KEYWORDS):
        return "person at risk of drowning"

    if contains_any(text, MISSING_PERSON_KEYWORDS):
        return "missing person"

    return None


# ============================================================
# URGENCY + SEVERITY
# ============================================================

def detect_urgency_and_severity(
    text: str,
) -> tuple[str, str, str]:
    """
    Determine:
        1. Urgency
        2. Severity
        3. Reason for the priority level

    critical:
        Immediate life-threatening situation.

    high:
        Serious emergency requiring rapid response.

    medium:
        Emergency requiring response but without
        explicit critical/high-risk evidence.
    """

    text_lower = text.lower()

    if contains_any(text_lower, CRITICAL_KEYWORDS):
        return (
            "critical",
            "critical",
            "Signal contains evidence of an immediate life-threatening situation.",
        )

    if contains_any(text_lower, HIGH_URGENCY_KEYWORDS):
        return (
            "high",
            "high",
            "Signal contains evidence requiring rapid emergency response.",
        )

    return (
        "medium",
        "medium",
        "Emergency evidence is present, but no critical or high-urgency indicator was detected.",
    )


# ============================================================
# INCIDENT EXTRACTION
# ============================================================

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
            classification_reason=None,
            urgency_reason=None,
            confidence=0.0,
            source=source,
            timestamp=timestamp,
        )

    # --------------------------------------------------------
    # Location
    # --------------------------------------------------------

    location = location_hint

    if not location:
        location = extract_location(text)

    # --------------------------------------------------------
    # Incident type + resource + explanation
    # --------------------------------------------------------

    (
        incident_type,
        primary_resource,
        classification_reason,
    ) = detect_incident_type(text)

    # --------------------------------------------------------
    # Vulnerability
    # --------------------------------------------------------

    vulnerability = detect_vulnerability(text)

    # --------------------------------------------------------
    # Urgency + severity + explanation
    # --------------------------------------------------------

    (
        urgency,
        severity,
        urgency_reason,
    ) = detect_urgency_and_severity(text)

    # --------------------------------------------------------
    # People affected
    # --------------------------------------------------------

    people_affected = extract_people_affected(text)

    # --------------------------------------------------------
    # Confidence
    # --------------------------------------------------------

    confidence = 0.80

    if location:
        confidence += 0.05

    if people_affected is not None:
        confidence += 0.05

    if incident_type != "emergency":
        confidence += 0.05

    confidence = round(
        min(confidence, 0.95),
        2,
    )

    # --------------------------------------------------------
    # Incident DNA
    # --------------------------------------------------------

    return IncidentDNA(
        incident_type=incident_type,
        location=location,
        latitude=latitude,
        longitude=longitude,
        people_affected=people_affected,
        vulnerability=vulnerability,
        urgency=urgency,
        severity=severity,
        primary_resource=primary_resource,
        evidence=text,
        classification_reason=classification_reason,
        urgency_reason=urgency_reason,
        confidence=confidence,
        source=source,
        timestamp=timestamp,
    )