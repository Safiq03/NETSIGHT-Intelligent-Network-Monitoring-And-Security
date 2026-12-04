from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_root_endpoint():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["application"] == "NETSIGHT"


def test_health_endpoint():

    response = client.get("/api/v1/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_security_headers():

    response = client.get("/api/v1/health")

    assert response.headers[
        "X-Content-Type-Options"
    ] == "nosniff"

    assert response.headers[
        "X-Frame-Options"
    ] == "DENY"


def test_invalid_device_request():

    response = client.post(
        "/api/v1/devices",
        json={
            "ip_address": "999.999.999.999"
        }
    )

    assert response.status_code == 422