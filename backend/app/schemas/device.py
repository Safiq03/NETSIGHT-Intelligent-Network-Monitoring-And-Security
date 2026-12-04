from datetime import datetime
from ipaddress import IPv4Address, IPv6Address
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator
)


class DeviceCreate(BaseModel):
    ip_address: IPv4Address | IPv6Address

    mac_address: str | None = Field(
        default=None,
        pattern=r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"
    )

    hostname: str = Field(
        default="Unknown", min_length=1, max_length=255
    )

    device_type: str = Field(
        default="Unknown", min_length=1, max_length=50
    )

    status: Literal[
        "online", "offline", "unknown"
    ] = "unknown"

    @field_validator("mac_address")
    @classmethod
    def normalize_mac(cls, value):
        return value.upper() if value else None


class DeviceResponse(DeviceCreate):
    id: int

    risk_score: int = Field(ge=0, le=100)

    first_seen: datetime
    last_seen: datetime

    model_config = ConfigDict(from_attributes=True)