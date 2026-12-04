from backend.app.models.device import Device
from backend.app.services.risk_service import RiskService


def test_identified_device():

    device = Device(
        id=1,
        ip_address="192.0.2.1",
        mac_address="AA:BB:CC:DD:EE:FF",
        hostname="Gateway",
        device_type="Router"
    )

    result = RiskService.assess(device)

    assert result["risk_score"] == 0
    assert result["severity"] == "info"


def test_unknown_device():

    device = Device(
        id=2,
        ip_address="192.0.2.10",
        mac_address="AA:BB:CC:DD:EE:FF",
        hostname="Unknown",
        device_type="Unknown"
    )

    result = RiskService.assess(device)

    assert result["risk_score"] == 25
    assert result["severity"] == "low"
    assert len(result["reasons"]) == 2


def test_missing_device_information():

    device = Device(
        id=3,
        ip_address="192.0.2.20",
        mac_address=None,
        hostname="Unknown",
        device_type="Unknown"
    )

    result = RiskService.assess(device)

    assert result["risk_score"] == 40
    assert result["severity"] == "medium"