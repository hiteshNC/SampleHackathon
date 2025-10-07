import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.fixture
def valid_payload():
    return {"email": "alice@example.com", "password": "secret123", "full_name": "Alice"}

@pytest.fixture
def invalid_email_payload():
    return {"email": "invalid-email", "password": "secret123", "full_name": "Alice"}

@pytest.fixture
def duplicate_email_payload():
    return {"email": "bob@example.com", "password": "secret123"}


def test_signup_valid_creates_user_and_201(valid_payload):
    r = client.post("/signup", json=valid_payload)
    assert r.status_code == 201
    body = r.json()
    assert "id" in body and body["email"] == "alice@example.com"


def test_signup_invalid_email_returns_400(invalid_email_payload):
    r = client.post("/signup", json=invalid_email_payload)
    assert r.status_code == 400


def test_signup_duplicate_email_conflict(duplicate_email_payload):
    r1 = client.post("/signup", json=duplicate_email_payload)
    assert r1.status_code == 201
    r2 = client.post("/signup", json=duplicate_email_payload)
    assert r2.status_code == 409
