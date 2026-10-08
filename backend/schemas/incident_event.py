
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class IncidentEventCreate(BaseModel):
    incident_id: int
    event_type: str
    description: str
    event_time: datetime

    source: str | None = None
    evidence: str | None = None


class IncidentEventResponse(BaseModel):
    id: int
    incident_id: int
    event_type: str
    description: str
    event_time: datetime

    source: str | None = None
    evidence: str | None = None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )