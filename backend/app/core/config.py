from ipaddress import IPv4Network

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "NETSIGHT"
    APP_VERSION: str = "0.1.0"

    APP_DESCRIPTION: str = (
        "Intelligent Network Monitoring and Security Platform"
    )

    API_PREFIX: str = "/api/v1"
    DATABASE_URL: str = "sqlite:///./netsight.db"

    DEBUG: bool = False

    MONITORING_ENABLED: bool = False

    MONITORING_INTERVAL: int = Field(
        default=60, ge=30
    )

    OFFLINE_THRESHOLD: int = Field(
        default=180, ge=60
    )

    NETWORK_CIDR: IPv4Network = IPv4Network(
        "192.0.2.0/24"
    )

    NETWORK_GATEWAY: str = "192.0.2.1"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()