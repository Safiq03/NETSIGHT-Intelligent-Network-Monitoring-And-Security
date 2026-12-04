from datetime import datetime, timezone

from sqlalchemy import (
    String, Integer, DateTime,
    ForeignKey, Text
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.database.session import Base


class SecurityEvent(Base):

    __tablename__ = "security_events"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    device_id: Mapped[int] = mapped_column(
        ForeignKey("devices.id"),
        index=True
    )

    event_type: Mapped[str] = mapped_column(
        String(100), index=True
    )

    severity: Mapped[str] = mapped_column(
        String(20)
    )

    description: Mapped[str] = mapped_column(
        Text
    )

    risk_score: Mapped[int] = mapped_column(
        Integer, default=0
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )