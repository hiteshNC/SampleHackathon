# Sample FastAPI App (Demo Target Repo)

This is a minimal FastAPI backend we will use to **demo the AI Jira → GitHub PR bot**.
It includes endpoints like homepage, health check, and **signup** (without strict email
validation yet), so you can create a Jira ticket like _"Add email validation in signup API"_
and let the bot generate a code change + PR.

## Endpoints
- `GET /` – homepage
- `GET /healthz` – health probe
- `POST /signup` – create a user (currently accepts any string `email`)
- `GET /users/{user_id}` – fetch a user by id

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 9000
```

## Run tests
```bash
pytest -q
```

## What the bot can change later
- Switch `SignupRequest.email: str` → `EmailStr` and return **400** for invalid addresses.
- Add/extend tests to cover invalid emails.
- Keep diffs small, touch only allowed paths.
