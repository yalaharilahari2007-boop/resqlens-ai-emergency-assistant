from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.signal import Signal
from backend.schemas.signal import SignalCreate, SignalResponse
from backend.services.signal_service import (
    create_signal,
    get_all_signals,
    get_signal_by_id,
)
from backend.src.intelligence.intelligence_pipeline import process_signal_db

from ai.extraction import extract_incident


router = APIRouter(
    prefix="/signals",
    tags=["Signals"],
)


@router.post(
    "",
    response_model=SignalResponse,
    status_code=201,
)
def create_signal_route(
    signal_data: SignalCreate,
    db: Session = Depends(get_db),
):
    """
    Receive and store a new raw signal.
    """

    return create_signal(
        db,
        signal_data,
    )


@router.get(
    "",
    response_model=list[SignalResponse],
)
def get_signals(
    db: Session = Depends(get_db),
):
    """
    Return all received signals.
    """

    return get_all_signals(db)


@router.get(
    "/{signal_id}",
    response_model=SignalResponse,
)
def get_signal(
    signal_id: int,
    db: Session = Depends(get_db),
):
    """
    Return a single signal by ID.
    """

    signal = get_signal_by_id(
        db,
        signal_id,
    )

    if signal is None:
        raise HTTPException(
            status_code=404,
            detail="Signal not found",
        )

    return signal


@router.post("/{signal_id}/process")
def process_signal_route(
    signal_id: int,
    db: Session = Depends(get_db),
):
    """
    Process a stored signal through:

    Member 2 AI
        ↓
    Incident DNA
        ↓
    Member 3 Intelligence
        ↓
    Database
    """

    signal: Signal | None = get_signal_by_id(
        db,
        signal_id,
    )

    if signal is None:
        raise HTTPException(
            status_code=404,
            detail="Signal not found",
        )

    # --------------------------------------------------
    # MEMBER 2 — AI UNDERSTANDING
    # --------------------------------------------------

    incident_dna = extract_incident(
        text=signal.content,
        source=signal.source,
        timestamp=signal.timestamp.isoformat(),
        latitude=signal.latitude,
        longitude=signal.longitude,
        location_hint=signal.location_text,
    )

    # Convert Pydantic IncidentDNA → dictionary
    incident_data = incident_dna.model_dump()

    # --------------------------------------------------
    # MEMBER 3 — INCIDENT INTELLIGENCE
    # --------------------------------------------------

    result = process_signal_db(
        db=db,
        signal=incident_data,
    )

    # Mark raw signal as processed
    signal.status = "PROCESSED"
    db.commit()

    return {
        "signal_id": signal.id,
        "is_emergency": True,
        "incident_dna": incident_data,
        "intelligence": {
            "action": result.get("action"),
            "incident_id": (
                result["incident"].id
                if result.get("incident") is not None
                else None
            ),
            "stage": result.get("stage"),
            "match_score": result.get("match_score"),
            "changes": result.get("changes", []),
        },
    }