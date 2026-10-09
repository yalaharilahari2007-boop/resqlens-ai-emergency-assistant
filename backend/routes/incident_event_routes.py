from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas.incident_event import (
    IncidentEventCreate,
    IncidentEventResponse,
)
from backend.services.incident_event_service import (
    create_incident_event,
    get_incident_events,
    get_incident_event_by_id,
)


router = APIRouter(
    prefix="/incident-events",
    tags=["Incident Events"],
)


@router.post(
    "",
    response_model=IncidentEventResponse,
    status_code=201,
)
def create_event(
    event_data: IncidentEventCreate,
    db: Session = Depends(get_db),
):
    """
    Create and store a new incident event.
    """

    try:
        return create_incident_event(
            db=db,
            event_data=event_data,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )


@router.get(
    "/incident/{incident_id}",
    response_model=list[IncidentEventResponse],
)
def get_events_for_incident(
    incident_id: int,
    db: Session = Depends(get_db),
):
    """
    Return all events belonging to an incident.
    """

    return get_incident_events(
        db=db,
        incident_id=incident_id,
    )


@router.get(
    "/{event_id}",
    response_model=IncidentEventResponse,
)
def get_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    """
    Return a single incident event by ID.
    """

    event = get_incident_event_by_id(
        db=db,
        event_id=event_id,
    )

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Incident event not found",
        )

    return event