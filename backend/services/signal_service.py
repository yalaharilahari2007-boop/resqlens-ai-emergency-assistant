
from datetime import datetime

from sqlalchemy.orm import Session

from backend.models.signal import Signal


def create_signal(db: Session, signal_data):
    signal = Signal(
        source=signal_data.source,
        signal_type=signal_data.signal_type,
        content=signal_data.content,
        timestamp=signal_data.timestamp,
        location_text=signal_data.location_text,
        latitude=signal_data.latitude,
        longitude=signal_data.longitude,
    )

    db.add(signal)
    db.commit()
    db.refresh(signal)

    return signal


def get_all_signals(db: Session):
    return (
        db.query(Signal)
        .order_by(Signal.created_at.desc())
        .all()
    )


def get_signal_by_id(db: Session, signal_id: int):
    return (
        db.query(Signal)
        .filter(Signal.id == signal_id)
        .first()
    )
