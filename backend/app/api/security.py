from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.database.session import get_db
from backend.app.models.device import Device
from backend.app.models.security_event import SecurityEvent
from backend.app.schemas.security_event import SecurityEventResponse
from backend.app.services.correlation_service import CorrelationService


router = APIRouter(
    prefix="/security",
    tags=["Security Intelligence"]
)


@router.post("/assess")
def assess_network(db: Session = Depends(get_db)):

    devices = db.scalars(
        select(Device)
    ).all()

    assessments = []

    try:

        for device in devices:

            result = CorrelationService.evaluate(
                db, device
            )

            assessments.append(result)

        db.commit()

    except Exception:

        db.rollback()
        raise

    return {
        "status": "completed",
        "devices_assessed": len(assessments),
        "assessments": assessments
    }


@router.get(
    "/events",
    response_model=list[SecurityEventResponse]
)
def get_security_events(
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):

    query = (
        select(SecurityEvent)
        .order_by(SecurityEvent.timestamp.desc())
        .limit(limit)
    )

    return list(db.scalars(query).all())


@router.get("/summary")
def security_summary(db: Session = Depends(get_db)):

    devices = db.scalars(
        select(Device)
    ).all()

    scores = [device.risk_score for device in devices]

    return {
        "total_devices": len(devices),

        "average_risk": round(
            sum(scores) / len(scores), 2
        ) if scores else 0,

        "critical_risk": sum(
            score >= 80 for score in scores
        ),

        "high_risk": sum(
            60 <= score < 80 for score in scores
        ),

        "medium_risk": sum(
            40 <= score < 60 for score in scores
        ),

        "low_risk": sum(
            20 <= score < 40 for score in scores
        ),

        "informational": sum(
            score < 20 for score in scores
        )
    }