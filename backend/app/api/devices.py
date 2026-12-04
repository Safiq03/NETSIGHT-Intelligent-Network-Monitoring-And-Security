from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from backend.app.database.session import get_db
from backend.app.schemas.device import (
    DeviceCreate,
    DeviceResponse
)
from backend.app.services.device_service import DeviceService


router = APIRouter(
    prefix="/devices",
    tags=["Device Inventory"]
)


@router.get("", response_model=list[DeviceResponse])
def list_devices(
    offset: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    return DeviceService.get_all(db, offset, limit)


@router.get("/{device_id}", response_model=DeviceResponse)
def get_device(
    device_id: int,
    db: Session = Depends(get_db)
):
    device = DeviceService.get_by_id(db, device_id)

    if device is None:
        raise HTTPException(
            status_code=404,
            detail="Device not found"
        )

    return device


@router.post("", response_model=DeviceResponse)
def register_device(
    data: DeviceCreate,
    db: Session = Depends(get_db)
):
    try:
        return DeviceService.upsert(db, data)
    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Device registration conflict. Retry request."
        )