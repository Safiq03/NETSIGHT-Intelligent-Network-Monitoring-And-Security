from datetime import datetime, timezone

from fastapi import APIRouter

from backend.app.core.config import settings


router = APIRouter(tags=["System Health"])


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }