from sqlalchemy.orm import Session

from backend.models.incident import Incident
from backend.schemas.incident import IncidentCreate, IncidentUpdate


def create_incident(
    db: Session,
    incident_data: IncidentCreate,
) -> Incident:
    """
    Create and store a new incident.
    """

    incident = Incident(
        incident_type=incident_data.incident_type,
        location=incident_data.location,
        latitude=incident_data.latitude,
        longitude=incident_data.longitude,
        urgency=incident_data.urgency,
        people_affected=incident_data.people_affected,
        status=incident_data.status,
    )

    db.add(incident)
    db.commit()
    db.refresh(incident)

    return incident


def get_all_incidents(
    db: Session,
) -> list[Incident]:
    """
    Return all incidents ordered by most recently updated.
    """

    return (
        db.query(Incident)
        .order_by(Incident.updated_at.desc())
        .all()
    )


def get_incident_by_id(
    db: Session,
    incident_id: int,
) -> Incident | None:
    """
    Return an incident by its ID.
    """

    return (
        db.query(Incident)
        .filter(Incident.id == incident_id)
        .first()
    )


def update_incident(
    db: Session,
    incident_id: int,
    incident_data: IncidentUpdate,
) -> Incident | None:
    """
    Update an existing incident.
    """

    incident = get_incident_by_id(
        db,
        incident_id,
    )

    if incident is None:
        return None

    update_data = incident_data.model_dump(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(incident, field, value)

    db.commit()
    db.refresh(incident)

    return incident


def get_active_incidents(
    db: Session,
) -> list[Incident]:
    """
    Return currently active incidents.
    """

    return (
        db.query(Incident)
        .filter(Incident.status == "ACTIVE")
        .order_by(Incident.updated_at.desc())
        .all()
    )


def get_recent_incidents(
    db: Session,
    limit: int = 20,
) -> list[Incident]:
    """
    Return the most recently created incidents.
    """

    return (
        db.query(Incident)
        .order_by(Incident.created_at.desc())
        .limit(limit)
        .all()
    )