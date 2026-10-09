from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SignalCreate(BaseModel):
    source: str = Field(
        min_length=1,
        max_length=50,
    )

    signal_type: str = Field(
        min_length=1,
        max_length=50,
    )

    content: str = Field(
        min_length=1,
    )

    timestamp: datetime

    location_text: str | None = Field(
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


class SignalResponse(BaseModel):
    id: int
    source: str
    signal_type: str
    content: str
    timestamp: datetime

    location_text: str | None = None
    latitude: float | None = None
    longitude: float | None = None

    status: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )