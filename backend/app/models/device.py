from datetime import datetime, timezone

from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.database.session import Base


class Device(Base):
    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    ip_address: Mapped[str] = mapped_column(
        String(45), unique=True, index=True
    )

    mac_address: Mapped[str | None] = mapped_column(
        String(17), nullable=True
    )

    hostname: Mapped[str] = mapped_column(
        String(255), default="Unknown"
    )

    device_type: Mapped[str] = mapped_column(
        String(50), default="Unknown"
    )

    status: Mapped[str] = mapped_column(
        String(20), default="unknown"
    )

    risk_score: Mapped[int] = mapped_column(
        Integer, default=0
    )

    first_seen: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    last_seen: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )