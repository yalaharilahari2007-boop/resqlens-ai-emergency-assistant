from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas.incident import (
    IncidentCreate,
    IncidentResponse,
    IncidentUpdate,
)
from backend.services.incident_service import (
    create_incident,
    get_all_incidents,
    get_incident_by_id,
    update_incident,
)


router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"],
)


@router.post(
    "",
    response_model=IncidentResponse,
    status_code=201,
)
def create_incident_route(
    incident_data: IncidentCreate,
    db: Session = Depends(get_db),
):
    """
    Create and store a new incident.
    """

    return create_incident(
        db=db,
        incident_data=incident_data,
    )


@router.get(
    "",
    response_model=list[IncidentResponse],
)
def get_incidents(
    db: Session = Depends(get_db),
):
    """
    Return all incidents.
    """

    return get_all_incidents(db=db)


@router.get(
    "/{incident_id}",
    response_model=IncidentResponse,
)
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db),
):
    """
    Return a single incident by ID.
    """

    incident = get_incident_by_id(
        db=db,
        incident_id=incident_id,
    )

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return incident


@router.put(
    "/{incident_id}",
    response_model=IncidentResponse,
)
def update_incident_route(
    incident_id: int,
    incident_data: IncidentUpdate,
    db: Session = Depends(get_db),
):
    """
    Update an existing incident.
    """

    incident = update_incident(
        db=db,
        incident_id=incident_id,
        incident_data=incident_data,
    )

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return incident