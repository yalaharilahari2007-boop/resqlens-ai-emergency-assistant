from datetime import datetime

from pydantic import BaseModel, ConfigDict


class IncidentCreate(BaseModel):
    incident_type: str
    location: str | None = None

    latitude: float | None = None
    longitude: float | None = None

    urgency: str = "MEDIUM"
    people_affected: int = 0
    status: str = "ACTIVE"


class IncidentUpdate(BaseModel):
    incident_type: str | None = None
    location: str | None = None

    latitude: float | None = None
    longitude: float | None = None

    urgency: str | None = None
    people_affected: int | None = None
    status: str | None = None


class IncidentResponse(BaseModel):
    id: int
    incident_type: str
    location: str | None = None

    latitude: float | None = None
    longitude: float | None = None

    urgency: str
    people_affected: int
    status: str

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )