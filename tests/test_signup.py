from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_signup_valid_creates_user_and_201():
    payload = {"email": "alice@example.com", "password": "secret123", "full_name": "Alice"}
    r = client.post("/signup", json=payload)
    assert r.status_code == 201
    body = r.json()
    assert "id" in body and body["email"] == "alice@example.com"

def test_signup_duplicate_email_conflict():
    payload = {"email": "bob@example.com", "password": "secret123"}
    r1 = client.post("/signup", json=payload)
    assert r1.status_code == 201
    r2 = client.post("/signup", json=payload)
    assert r2.status_code == 409

def test_signup_invalid_email_format():
    payload = {"email": "invalid-email", "password": "secret123", "full_name": "Invalid"}
    r = client.post("/signup", json=payload)
    assert r.status_code == 400
    assert r.json()["detail"][0]["msg"] == "value is not a valid email address"
