import pytest

from pydantic import ValidationError
from backend.app.schemas.device import DeviceCreate


def test_valid_device():

    device = DeviceCreate(
        ip_address="192.0.2.10",
        mac_address="aa:bb:cc:dd:ee:ff",
        hostname="Test Device",
        status="online"
    )

    assert str(device.ip_address) == "192.0.2.10"

    assert device.mac_address == "AA:BB:CC:DD:EE:FF"


def test_invalid_ip():

    with pytest.raises(ValidationError):

        DeviceCreate(
            ip_address="999.999.999.999"
        )


def test_invalid_mac():

    with pytest.raises(ValidationError):

        DeviceCreate(
            ip_address="192.0.2.10",
            mac_address="invalid-mac"
        )


def test_invalid_status():

    with pytest.raises(ValidationError):

        DeviceCreate(
            ip_address="192.0.2.10",
            status="invalid"
        )