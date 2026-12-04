import asyncio
import logging

from datetime import datetime, timedelta, timezone

from sqlalchemy import select

from backend.app.core.config import settings
from backend.app.database.session import SessionLocal
from backend.app.models.device import Device

from backend.app.services.discovery_service import DiscoveryService
from backend.app.services.device_service import DeviceService
from backend.app.services.correlation_service import CorrelationService
from backend.app.services.websocket_service import manager


logger = logging.getLogger(__name__)


class MonitoringService:

    def __init__(self):

        self.running = settings.MONITORING_ENABLED
        self.last_scan = None
        self.scan_count = 0
        self.last_error = None

    def scan_once(self):

        discovered = DiscoveryService.discover(
            str(settings.NETWORK_CIDR)
        )

        if not discovered:
            raise RuntimeError(
                "No ARP responses received. Status unchanged."
            )

        with SessionLocal() as db:

            for device in discovered:
                DeviceService.upsert(db, device)

            devices = db.scalars(
                select(Device)
            ).all()

            cutoff = (
                datetime.now(timezone.utc)
                - timedelta(seconds=settings.OFFLINE_THRESHOLD)
            )

            for device in devices:

                last_seen = device.last_seen

                if last_seen.tzinfo is None:
                    last_seen = last_seen.replace(
                        tzinfo=timezone.utc
                    )

                if last_seen < cutoff:
                    device.status = "offline"

                CorrelationService.evaluate(db, device)

            db.commit()

            return len(discovered)

    async def run(self):

        while True:

            if not self.running:

                await asyncio.sleep(1)
                continue

            try:

                count = await asyncio.to_thread(
                    self.scan_once
                )

                self.last_scan = datetime.now(
                    timezone.utc
                ).isoformat()

                self.scan_count += 1
                self.last_error = None

                await manager.broadcast({
                    "type": "network_update",
                    "devices_found": count,
                    "timestamp": self.last_scan
                })

            except Exception as exc:

                self.last_error = str(exc)

                logger.exception(
                    "Automatic monitoring failed"
                )

            await asyncio.sleep(
                settings.MONITORING_INTERVAL
            )


monitor = MonitoringService()