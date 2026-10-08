from sqlalchemy.orm import Session

from backend.models.incident_event import IncidentEvent
from backend.schemas.incident_event import IncidentEventCreate


def create_incident_event(
    db: Session,
    event_data: IncidentEventCreate,
) -> IncidentEvent:

    event = IncidentEvent(
        incident_id=event_data.incident_id,
        event_type=event_data.event_type,
        description=event_data.description,
        event_time=event_data.event_time,
        source=event_data.source,
        evidence=event_data.evidence,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event