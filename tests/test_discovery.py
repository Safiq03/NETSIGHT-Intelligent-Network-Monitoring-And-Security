import pytest

from ipaddress import IPv4Network

from backend.app.core.config import settings
from backend.app.services.discovery_service import DiscoveryService


def test_unauthorized_network(monkeypatch):

    monkeypatch.setattr(
        settings,
        "NETWORK_CIDR",
        IPv4Network("192.0.2.0/24")
    )

    with pytest.raises(
        ValueError,
        match="outside the allowed scope"
    ):

        DiscoveryService.discover(
            "198.51.100.0/24"
        )


def test_invalid_network():

    with pytest.raises(ValueError):

        DiscoveryService.discover(
            "invalid-network"
        )


def test_oversized_network(monkeypatch):

    monkeypatch.setattr(
        settings,
        "NETWORK_CIDR",
        IPv4Network("10.0.0.0/8")
    )

    with pytest.raises(
        ValueError,
        match="too large"
    ):

        DiscoveryService.discover(
            "10.0.0.0/16"
        )