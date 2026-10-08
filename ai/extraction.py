from ai.incident_dna import IncidentDNA


def extract_incident(text: str, source: str, timestamp: str) -> IncidentDNA:
    """
    Convert an emergency text signal into Incident DNA.

    AI extraction will be connected here next.
    """

    # Temporary placeholder.
    # We will replace this with OpenAI extraction.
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