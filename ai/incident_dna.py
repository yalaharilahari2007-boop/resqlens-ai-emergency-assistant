from typing import Optional
from pydantic import BaseModel


class IncidentDNA(BaseModel):
    incident_type: str
    location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    people_affected: Optional[int] = None
    vulnerability: Optional[str] = None
    urgency: str
    severity: str
    primary_resource: Optional[str] = None
    evidence: Optional[str] = None
    confidence: float
    source: str
    timestamp: str