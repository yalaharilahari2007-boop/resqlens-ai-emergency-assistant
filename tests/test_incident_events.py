from datetime import datetime, timezone

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_get_events_for_existing_incident():
    response = client.get("/incident-events/incident/1")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_missing_incident_event():
    response = client.get("/incident-events/999999")
    assert response.status_code == 404


def test_create_incident_event():
    event_data = {
        "incident_id": 1,
        "event_type": "status_update",
        "description": "Automated test incident event",
        "event_time": datetime.now(timezone.utc).isoformat(),
        "source": "pytest",
        "evidence": "Test evidence",
    }

    response = client.post("/incident-events", json=event_data)

    assert response.status_code == 201

    created_event = response.json()
    assert created_event["incident_id"] == 1
    assert created_event["event_type"] == "status_update"
    assert created_event["description"] == "Automated test incident event"
    assert created_event["source"] == "pytest"
    assert created_event["evidence"] == "Test evidence"
    assert "id" in created_event
