import re


LOCATION_PATTERNS = [
    r"\bnear\s+(.{2,80})",
    r"\bat\s+(.{2,80})",
    r"\bin\s+(.{2,80})",
    r"\bbeside\s+(.{2,80})",
    r"\bbehind\s+(.{2,80})",
    r"\bopposite\s+(.{2,80})",
    r"\bclose to\s+(.{2,80})",
    r"\bnext to\s+(.{2,80})",
    r"\baround\s+(.{2,80})",
]


INVALID_LOCATIONS = {
    "an accident",
    "a accident",
    "the accident",
    "an emergency",
    "a emergency",
    "the emergency",
    "a fire",
    "the fire",
    "an fire",
    "a flood",
    "the flood",
    "a hospital",
    "the hospital",
    "an hospital",
}


def clean_location(location: str) -> str:
    location = location.strip()

    location = re.split(
        r"[.!?,;:]\s+|\b(?:and|but|please|help)\b",
        location,
        maxsplit=1,
        flags=re.IGNORECASE,
    )[0]

    location = re.sub(r"\s+", " ", location)

    return location.strip(" -")


def extract_location(text: str) -> str | None:
    """
    Extract location information without using
    a fixed list of cities or landmarks.

    The function avoids obvious non-location phrases
    such as 'an accident' or 'a fire'.
    """

    if not text:
        return None

    candidates = []

    for pattern in LOCATION_PATTERNS:
        matches = re.findall(
            pattern,
            text,
            flags=re.IGNORECASE,
        )

        for match in matches:
            cleaned = clean_location(match)

            if len(cleaned) < 2:
                continue

            if cleaned.lower() in INVALID_LOCATIONS:
                continue

            candidates.append(cleaned)

    if not candidates:
        return None

    unique_candidates = list(dict.fromkeys(candidates))

    return unique_candidates[0]