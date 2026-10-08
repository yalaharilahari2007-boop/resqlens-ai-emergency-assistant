from sqlalchemy.orm import Session

from backend.models.incident import Incident
from backend.models.incident_event import IncidentEvent
from backend.schemas.incident_event import IncidentEventCreate


def create_incident_event(
    db: Session,
    event_data: IncidentEventCreate,
) -> IncidentEvent:
    """
    Create and store a new incident event.

    The incident must exist before an event can be created.
    """

    incident = (
        db.query(Incident)
        .filter(Incident.id == event_data.incident_id)
        .first()
    )

    if incident is None:
        raise ValueError("Incident not found")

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


def get_incident_events(
    db: Session,
    incident_id: int,
) -> list[IncidentEvent]:
    """
    Return all events belonging to an incident.
    """

    return (
        db.query(IncidentEvent)
        .filter(IncidentEvent.incident_id == incident_id)
        .order_by(IncidentEvent.event_time.desc())
        .all()
    )


def get_incident_event_by_id(
    db: Session,
    event_id: int,
) -> IncidentEvent | None:
    """
    Return a single incident event by ID.
    """

    return (
        db.query(IncidentEvent)
        .filter(IncidentEvent.id == event_id)
        .first()
    )
