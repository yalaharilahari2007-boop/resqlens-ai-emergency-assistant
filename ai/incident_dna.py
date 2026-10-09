from typing import Optional

from pydantic import BaseModel


class IncidentDNA(BaseModel):
    """
    Structured representation of an emergency incident.

    This object is shared between the AI pipeline and the
    downstream incident intelligence system.
    """

    # --------------------------------------------------------
    # Core incident classification
    # --------------------------------------------------------

    incident_type: str

    # --------------------------------------------------------
    # Location
    # --------------------------------------------------------

    location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    # --------------------------------------------------------
    # People and vulnerability
    # --------------------------------------------------------

    people_affected: Optional[int] = None
    vulnerability: Optional[str] = None

    # --------------------------------------------------------
    # Priority
    # --------------------------------------------------------

    urgency: str
    severity: str

    # --------------------------------------------------------
    # Response
    # --------------------------------------------------------

    primary_resource: Optional[str] = None

    # --------------------------------------------------------
    # Evidence and explainability
    # --------------------------------------------------------

    evidence: Optional[str] = None
    classification_reason: Optional[str] = None
    urgency_reason: Optional[str] = None

    # --------------------------------------------------------
    # Confidence / provenance
    # --------------------------------------------------------

    confidence: float
    source: str
    timestamp: str