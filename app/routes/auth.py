from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas import SignupRequest, UserOut
from app.services.users import UserStore
from app.state import store as global_store

router = APIRouter(tags=["auth"])

def get_store() -> UserStore:
    # For demo, use a global in-memory store
    return global_store

@router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(payload: SignupRequest, store: UserStore = Depends(get_store)):
    # NOTE: intentionally no strict email validation here.
    # The AI bot will later change this to enforce EmailStr / regex and return 400 on invalid input.
    existing = store.find_by_email(payload.email)
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    doc = store.create_user(email=payload.email, password=payload.password, full_name=payload.full_name)
    return {"id": doc["id"], "email": doc["email"], "full_name": doc["full_name"], "created_at": doc["created_at"]}
