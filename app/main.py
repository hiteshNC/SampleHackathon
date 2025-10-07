from fastapi import FastAPI
from app.routes import home, auth, users

app = FastAPI(title="Sample FastAPI Repo for AI PR Bot Demo")

# Routers
app.include_router(home.router)
app.include_router(auth.router)
app.include_router(users.router)
