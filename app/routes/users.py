from fastapi import APIRouter, HTTPException
from app.state import store

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/{user_id}")
def get_user(user_id: str):
    doc = store.get_user(user_id)
    if not doc:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": doc["id"], "email": doc["email"], "full_name": doc["full_name"], "created_at": doc["created_at"]}
