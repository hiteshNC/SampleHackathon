from fastapi import APIRouter

router = APIRouter()

@router.get("/", tags=["home"])
def homepage():
    return {"message": "Welcome to the Sample FastAPI App"}

@router.get("/healthz", tags=["health"])
def healthz():
    return {"status": "ok"}
