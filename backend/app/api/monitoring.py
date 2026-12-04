from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

from backend.app.core.config import settings
from backend.app.services.monitoring_service import monitor
from backend.app.services.websocket_service import manager


router = APIRouter(
    prefix="/monitoring",
    tags=["Live Monitoring"]
)


@router.get("/status")
async def monitoring_status():

    return {
        "running": monitor.running,
        "interval_seconds": settings.MONITORING_INTERVAL,
        "last_scan": monitor.last_scan,
        "scan_count": monitor.scan_count,
        "last_error": monitor.last_error
    }


@router.post("/start")
async def start_monitoring():

    monitor.running = True

    return {
        "status": "started"
    }


@router.post("/stop")
async def stop_monitoring():

    monitor.running = False

    return {
        "status": "stopping"
    }


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    try:

        await websocket.send_json({
            "type": "connected",
            "message": "NETSIGHT WebSocket connected"
        })

        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        pass

    finally:
        manager.disconnect(websocket)