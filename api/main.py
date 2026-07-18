from fastapi import FastAPI
from .database import engine, Base
from .auth import router

from . import models


app = FastAPI(
    title="Personal Finance Dashboard API"
)


# Create database tables
Base.metadata.create_all(
    bind=engine
)


# Add authentication routes
app.include_router(
    router,
    prefix="/auth",
    tags=["Authentication"]
)


@app.get("/")
def home():
    return {
        "message": "Finance Dashboard API running"
    }