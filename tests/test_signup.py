import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.parametrize("email", [
    "plainaddress",
    "@missingusername.com",
    "username@.com.my",
    "username123@.com",
    "username123@.com.com",
    ".username@username.com",
    "username@username.com.",
    "username@username..com",
])
def test_signup_invalid_email_format(email):
    payload = {"email": email, "password": "secret123", "full_name": "Test User"}
    response = client.post("/signup", json=payload)
    assert response.status_code == 422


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
