from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models.device import Device
from backend.app.schemas.device import DeviceCreate


class DeviceService:

    @staticmethod
    def get_all(db: Session, offset=0, limit=100):
        query = (
            select(Device)
            .order_by(Device.id)
            .offset(offset)
            .limit(limit)
        )

        return list(db.scalars(query).all())

    @staticmethod
    def get_by_id(db: Session, device_id: int):
        return db.get(Device, device_id)

    @staticmethod
    def upsert(db: Session, data: DeviceCreate):
        ip_address = str(data.ip_address)

        query = select(Device).where(
            Device.ip_address == ip_address
        )

        device = db.scalar(query)

        values = data.model_dump()
        values["ip_address"] = ip_address

        if device:
            for key, value in values.items():
                setattr(device, key, value)

            device.last_seen = datetime.now(timezone.utc)

        else:
            device = Device(**values)
            db.add(device)

        try:
            db.commit()
            db.refresh(device)
        except Exception:
            db.rollback()
            raise

        return device