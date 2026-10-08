from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.incident import Incident
from backend.schemas.incident import IncidentResponse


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

    return (
        db.query(Incident)
        .order_by(Incident.updated_at.desc())
        .all()
    )


@router.get(
    "/active",
    response_model=list[IncidentResponse],
)
def get_active_incidents(
    db: Session = Depends(get_db),
):
    """
    Return currently active incidents.
    """

    return (
        db.query(Incident)
        .filter(Incident.status == "ACTIVE")
        .order_by(Incident.updated_at.desc())
        .all()
    )


@router.get(
    "/recent",
    response_model=list[IncidentResponse],
)
def get_recent_incidents(
    db: Session = Depends(get_db),
):
    """
    Return recent incidents for the responder dashboard.
    """

    return (
        db.query(Incident)
        .order_by(Incident.created_at.desc())
        .limit(20)
        .all()
    )