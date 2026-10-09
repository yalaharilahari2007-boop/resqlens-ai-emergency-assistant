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
