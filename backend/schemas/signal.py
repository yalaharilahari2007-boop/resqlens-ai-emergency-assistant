from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SignalCreate(BaseModel):
    source: str
    signal_type: str
    content: str
    timestamp: datetime

    location_text: str | None = None
    latitude: float | None = None
    longitude: float | None = None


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