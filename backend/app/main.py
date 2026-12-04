import asyncio

from contextlib import asynccontextmanager, suppress

from fastapi import FastAPI

from backend.app.core.config import settings
from backend.app.database.session import Base, engine

from backend.app.models.device import Device
from backend.app.models.security_event import SecurityEvent

from backend.app.api.health import router as health_router
from backend.app.api.devices import router as devices_router
from backend.app.api.discovery import router as discovery_router
from backend.app.api.security import router as security_router
from backend.app.api.monitoring import router as monitoring_router

from backend.app.services.monitoring_service import monitor
from backend.app.core.middleware import SecurityHeadersMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    task = asyncio.create_task(
        monitor.run()
    )

    try:
        yield

    finally:

        task.cancel()

        with suppress(asyncio.CancelledError):
            await task

        engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan
)
app.add_middleware(SecurityHeadersMiddleware)

for router in [
    health_router,
    devices_router,
    discovery_router,
    security_router,
    monitoring_router
]:

    app.include_router(
        router,
        prefix=settings.API_PREFIX
    )


@app.get("/", tags=["General"])
def root():

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "message": "NETSIGHT API is running",
        "documentation": "/docs"
    }