from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class IncidentEventCreate(BaseModel):
    incident_id: int = Field(
        gt=0,
    )

    event_type: str = Field(
        min_length=1,
        max_length=50,
    )

    description: str = Field(
        min_length=1,
    )

    event_time: datetime

    source: str | None = Field(
        default=None,
        max_length=100,
    )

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