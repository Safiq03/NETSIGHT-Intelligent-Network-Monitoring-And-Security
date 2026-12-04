from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class SecurityEventResponse(BaseModel):

    id: int
    device_id: int
    event_type: str

    severity: Literal[
        "info", "low", "medium", "high", "critical"
    ]

    description: str

    risk_score: int = Field(ge=0, le=100)

    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)