from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas import SignupRequest, UserOut
from app.services.users import UserStore
from app.routes.auth import get_store

router = APIRouter()

@router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(payload: SignupRequest, store: UserStore = Depends(get_store)):
    existing = store.find_by_email(payload.email)
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    doc = store.create_user(email=payload.email, password=payload.password, full_name=payload.full_name)
    return {"id": doc["id"], "email": doc["email"], "full_name": doc["full_name"], "created_at": doc["created_at"]}
