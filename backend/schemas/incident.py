from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class IncidentCreate(BaseModel):
    incident_type: str = Field(
        min_length=1,
        max_length=100,
    )

    location: str | None = Field(
        default=None,
        max_length=255,
    )

    latitude: float | None = Field(
        default=None,
        ge=-90,
        le=90,
    )

    longitude: float | None = Field(
        default=None,
        ge=-180,
        le=180,
    )

    urgency: str = Field(
        default="MEDIUM",
        min_length=1,
        max_length=20,
    )

    people_affected: int = Field(
        default=0,
        ge=0,
    )

    status: str = Field(
        default="ACTIVE",
        min_length=1,
        max_length=50,
    )


class IncidentUpdate(BaseModel):
    incident_type: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    location: str | None = Field(
        default=None,
        max_length=255,
    )

    latitude: float | None = Field(
        default=None,
        ge=-90,
        le=90,
    )

    longitude: float | None = Field(
        default=None,
        ge=-180,
        le=180,
    )

    urgency: str | None = Field(
        default=None,
        min_length=1,
        max_length=20,
    )

    people_affected: int | None = Field(
        default=None,
        ge=0,
    )

    status: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
    )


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