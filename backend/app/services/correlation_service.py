from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.device import Device
from backend.app.models.security_event import SecurityEvent
from backend.app.services.risk_service import RiskService


class CorrelationService:

    @staticmethod
    def evaluate(db: Session, device: Device):

        assessment = RiskService.assess(device)

        score = assessment["risk_score"]
        severity = assessment["severity"]
        reasons = assessment["reasons"]

        device.risk_score = score

        if score < 20:
            return assessment

        event_type = "DEVICE_IDENTIFICATION_RISK"
        description = "; ".join(reasons)

        cutoff = (
            datetime.now(timezone.utc)
            - timedelta(minutes=30)
        )

        existing_event = db.scalar(
            select(SecurityEvent)
            .where(
                SecurityEvent.device_id == device.id,
                SecurityEvent.event_type == event_type,
                SecurityEvent.description == description,
                SecurityEvent.risk_score == score,
                SecurityEvent.timestamp >= cutoff
            )
            .limit(1)
        )

        if existing_event is None:

            event = SecurityEvent(
                device_id=device.id,
                event_type=event_type,
                severity=severity,
                description=description,
                risk_score=score
            )

            db.add(event)

        return assessment