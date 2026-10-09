from sqlalchemy.orm import Session

from backend.models.signal import Signal
from backend.schemas.signal import SignalCreate
from backend.src.intelligence.intelligence_pipeline import process_signal_db


def create_signal(
    db: Session,
    signal_data: SignalCreate,
) -> Signal:
    """
    Create and store a new raw signal.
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


def get_all_signals(
    db: Session,
) -> list[Signal]:
    """
    Return all signals ordered by newest first.
    """

    return (
        db.query(Signal)
        .order_by(Signal.timestamp.desc())
        .all()
    )


def get_signal_by_id(
    db: Session,
    signal_id: int,
) -> Signal | None:
    """
    Return a signal by its ID.
    """

    return (
        db.query(Signal)
        .filter(Signal.id == signal_id)
        .first()
    )