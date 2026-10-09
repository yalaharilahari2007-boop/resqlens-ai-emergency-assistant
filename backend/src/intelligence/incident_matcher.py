from datetime import datetime
from math import radians, sin, cos, sqrt, atan2
from rapidfuzz import fuzz


MATCH_THRESHOLD = 70


def calculate_distance_km(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates in kilometers."""

    R = 6371

    lat1 = radians(lat1)
    lat2 = radians(lat2)

    dlat = lat2 - lat1
    dlon = radians(lon2 - lon1)

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1)
        * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c


def location_score(
    lat1,
    lon1,
    lat2,
    lon2,
    location1=None,
    location2=None,
):
    """
    Give a score based on geographic distance.

    If GPS coordinates are unavailable, compare location text instead.
    Maximum location score = 40.
    """

    # Use geographic distance when both coordinates are available
    if None not in (lat1, lon1, lat2, lon2):

        distance = calculate_distance_km(
            lat1,
            lon1,
            lat2,
            lon2,
        )

        if distance <= 0.5:
            return 40

        if distance <= 2:
            return 25

        if distance <= 5:
            return 10

        return 0

    # GPS unavailable → use location text
    if location1 and location2:

        similarity = fuzz.token_set_ratio(
            str(location1),
            str(location2),
        )

        if similarity >= 90:
            return 40

        if similarity >= 70:
            return 25

        if similarity >= 50:
            return 10

    return 0


def time_score(timestamp1, timestamp2):
    """
    Compare timestamps.
    Maximum score = 20.
    Supports both datetime objects and ISO timestamp strings.
    """

    if isinstance(timestamp1, str):
        timestamp1 = datetime.fromisoformat(timestamp1)

    if isinstance(timestamp2, str):
        timestamp2 = datetime.fromisoformat(timestamp2)

    difference_minutes = abs(
        (timestamp1 - timestamp2).total_seconds()
    ) / 60

    if difference_minutes <= 30:
        return 20

    if difference_minutes <= 60:
        return 15

    if difference_minutes <= 180:
        return 5

    return 0


def type_score(type1, type2):
    """Compare incident types."""

    if not type1 or not type2:
        return 0

    if type1.lower() == type2.lower():
        return 10

    return 0


def text_score(text1, text2):
    """Compare incident descriptions."""

    if not text1 or not text2:
        return 0

    similarity = fuzz.token_set_ratio(
        text1,
        text2,
    )

    return (similarity / 100) * 30


def calculate_match_score(new_signal, existing_incident):
    """Calculate total score between a signal and an incident."""

    score = 0

    # Location = 40 points
    score += location_score(
        new_signal.get("latitude"),
        new_signal.get("longitude"),
        existing_incident.get("latitude"),
        existing_incident.get("longitude"),
        new_signal.get("location"),
        existing_incident.get("location"),
    )

    # Time = 20 points
    score += time_score(
        new_signal["timestamp"],
        existing_incident["last_updated"],
    )

    # Incident type = 10 points
    score += type_score(
        new_signal["incident_type"],
        existing_incident["incident_type"],
    )

    # Text = 30 points
    score += text_score(
        new_signal.get("evidence", ""),
        existing_incident.get("description", ""),
    )

    return round(score, 2)


def match_incident(new_signal, existing_incidents):
    """Find the best matching existing incident."""

    best_incident = None
    best_score = 0

    for incident in existing_incidents:

        score = calculate_match_score(
            new_signal,
            incident,
        )

        if score > best_score:
            best_score = score
            best_incident = incident

    if best_score >= MATCH_THRESHOLD:

        return {
            "matched": True,
            "incident_id": best_incident["incident_id"],
            "score": best_score,
        }

    return {
        "matched": False,
        "incident_id": None,
        "score": best_score,
    }