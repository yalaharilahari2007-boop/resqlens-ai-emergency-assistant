import re


# Common words that indicate the text following them is likely
# to contain a location or landmark.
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


def clean_location(location: str) -> str:
    """
    Clean a location candidate extracted from noisy text.
    """

    location = location.strip()

    # Stop when another sentence begins.
    location = re.split(
        r"[.!?,;:]\s+|\b(?:and|but|please|help)\b",
        location,
        maxsplit=1,
        flags=re.IGNORECASE,
    )[0]

    # Remove excessive whitespace.
    location = re.sub(r"\s+", " ", location)

    return location.strip(" -")


def extract_location(text: str) -> str | None:
    """
    Generic location extraction.

    Does not depend on a fixed city, landmark, road,
    hospital, station, or building list.
    """

    if not text:
        return None

    candidates = []

    for pattern in LOCATION_PATTERNS:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)

        for match in matches:
            cleaned = clean_location(match)

            if len(cleaned) >= 2:
                candidates.append(cleaned)

    if not candidates:
        return None

    # Remove duplicates while preserving order.
    unique_candidates = list(dict.fromkeys(candidates))

    # Prefer the first useful location candidate.
    return unique_candidates[0]