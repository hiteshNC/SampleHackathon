from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_homepage():
    resp = client.get("/")
    assert resp.status_code == 200
    body = resp.json()
    assert "message" in body and "welcome" in body["message"].lower()

def test_healthz():
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"
