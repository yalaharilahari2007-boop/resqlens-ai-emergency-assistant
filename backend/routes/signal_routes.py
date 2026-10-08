from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.schemas.signal import SignalCreate, SignalResponse
from backend.services.signal_service import (
    create_signal,
    get_all_signals,
    get_signal_by_id,
)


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