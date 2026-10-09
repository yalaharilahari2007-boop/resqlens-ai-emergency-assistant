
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