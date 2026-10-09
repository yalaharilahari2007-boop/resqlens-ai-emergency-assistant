

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_responder_incidents():
    response = client.get("/responder/incidents")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_responder_active_incidents():
    response = client.get("/responder/active")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_responder_recent_incidents():
    response = client.get("/responder/recent")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) <= 20