
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_get_incidents():
    response = client.get("/incidents")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_existing_incident():
    response = client.get("/incidents/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_missing_incident():
    response = client.get("/incidents/999999")
    assert response.status_code == 404


def test_create_incident():
    payload = {
        "incident_type": "TEST_EMERGENCY",
        "location": "Test location",
        "latitude": 12.9716,
        "longitude": 77.5946,
        "urgency": "HIGH",
        "people_affected": 2,
        "status": "ACTIVE",
    }

    response = client.post("/incidents", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["incident_type"] == "TEST_EMERGENCY"
    assert data["urgency"] == "HIGH"
    assert data["people_affected"] == 2
    assert data["status"] == "ACTIVE"
    assert "id" in data
