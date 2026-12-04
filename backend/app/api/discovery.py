import logging
from time import perf_counter

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.database.session import get_db
from backend.app.schemas.discovery import (
    DiscoveryRequest,
    DiscoveryResponse
)
from backend.app.services.discovery_service import (
    DiscoveryService
)
from backend.app.services.device_service import (
    DeviceService
)


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/discovery",
    tags=["Network Discovery"]
)


@router.post("/scan", response_model=DiscoveryResponse)
def scan_network(
    request: DiscoveryRequest,
    db: Session = Depends(get_db)
):

    start_time = perf_counter()

    try:
        discovered = DiscoveryService.discover(
            str(request.network)
        )

        saved_devices = []

        for device in discovered:
            saved = DeviceService.upsert(db, device)
            saved_devices.append(saved)

        duration = round(
            perf_counter() - start_time, 2
        )

        return {
            "status": "completed",
            "network": str(request.network),
            "devices_found": len(saved_devices),
            "duration_seconds": duration,
            "devices": saved_devices
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    except Exception as exc:
        logger.exception("Network discovery failed")

        raise HTTPException(
            status_code=500,
            detail="Network discovery failed. Check server logs."
        ) from exc