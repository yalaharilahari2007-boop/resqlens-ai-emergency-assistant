from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.signal import Signal
from backend.schemas.signal import SignalCreate, SignalResponse


router = APIRouter(
    prefix="/signals",
    tags=["Signals"],
)


@router.post(
    "",
    response_model=SignalResponse,
    status_code=201,
)
def create_signal(
    signal_data: SignalCreate,
    db: Session = Depends(get_db),
):
    """
    Receive and store a new signal.
    """

    signal = Signal(
        source=signal_data.source,
        signal_type=signal_data.signal_type,
        content=signal_data.content,
        timestamp=signal_data.timestamp,
        location_text=signal_data.location_text,
        latitude=signal_data.latitude,
        longitude=signal_data.longitude,
        status="RECEIVED",
    )

    db.add(signal)
    db.commit()
    db.refresh(signal)

    return signal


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

    return (
        db.query(Signal)
        .order_by(Signal.timestamp.desc())
        .all()
    )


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

    signal = (
        db.query(Signal)
        .filter(Signal.id == signal_id)
        .first()
    )

    if signal is None:
        raise HTTPException(
            status_code=404,
            detail="Signal not found",
        )

    return signal