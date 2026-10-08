from datetime import datetime

from sqlalchemy import DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class HourlyMetric(Base):
    __tablename__ = "hourly_metrics"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    hour: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        index=True,
    )

    total_signals: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    total_incidents: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    active_incidents: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    resolved_incidents: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"<HourlyMetric("
            f"id={self.id}, "
            f"hour={self.hour}, "
            f"total_signals={self.total_signals}, "
            f"total_incidents={self.total_incidents}, "
            f"active_incidents={self.active_incidents}, "
            f"resolved_incidents={self.resolved_incidents}"
            f")>"
        )