from ipaddress import IPv4Network

from pydantic import BaseModel

from backend.app.schemas.device import DeviceResponse

from backend.app.core.config import settings

class DiscoveryRequest(BaseModel):

    network: IPv4Network = settings.NETWORK_CIDR


class DiscoveryResponse(BaseModel):

    status: str
    network: str
    devices_found: int
    duration_seconds: float
    devices: list[DeviceResponse]