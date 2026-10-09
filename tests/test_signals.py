


from datetime import datetime, timezone

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_get_signals():
    response = client.get("/signals")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_existing_signal():
    response = client.get("/signals/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_missing_signal():
    response = client.get("/signals/999999")
    assert response.status_code == 404


def test_create_signal():
    payload = {
        "source": "pytest",
        "signal_type": "EMERGENCY",
        "content": "Test emergency signal",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "location_text": "Test location",
        "latitude": 12.9716,
        "longitude": 77.5946,
    }

    response = client.post("/signals", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["source"] == "pytest"
    assert data["signal_type"] == "EMERGENCY"
    assert data["content"] == "Test emergency signal"
    assert data["status"] == "RECEIVED"
    assert "id" in data