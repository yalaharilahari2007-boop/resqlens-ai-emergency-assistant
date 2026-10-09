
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