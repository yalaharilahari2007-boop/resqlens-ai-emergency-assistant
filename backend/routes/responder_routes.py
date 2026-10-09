from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas.incident import IncidentResponse
from backend.services.incident_service import (
    get_active_incidents,
    get_all_incidents,
    get_recent_incidents,
)


router = APIRouter(
    prefix="/responder",
    tags=["Responder"],
)


@router.get(
    "/incidents",
    response_model=list[IncidentResponse],
)
def get_responder_incidents(
    db: Session = Depends(get_db),
):
    """
    Return all incidents for the responder dashboard.
    """

    return get_all_incidents(db=db)


@router.get(
    "/active",
    response_model=list[IncidentResponse],
)
def get_active_incidents_route(
    db: Session = Depends(get_db),
):
    """
    Return currently active incidents.
    """

    return get_active_incidents(db=db)


@router.get(
    "/recent",
    response_model=list[IncidentResponse],
)
def get_recent_incidents_route(
    db: Session = Depends(get_db),
):
    """
    Return recent incidents for the responder dashboard.
    """

    return get_recent_incidents(
        db=db,
        limit=20,
    )