"""Minimal FastAPI entrypoint for Clinic Inbox Copilot."""

from fastapi import FastAPI
from pydantic import BaseModel

from app.config import settings


class HealthResponse(BaseModel):
    """Structured response returned by the health check endpoint."""

    status: str
    app: str
    environment: str
    version: str


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)


@app.get("/health", response_model=HealthResponse, tags=["health"])
def get_health() -> HealthResponse:
    """Return basic service health and environment metadata."""
    return HealthResponse(
        status="ok",
        app=settings.app_name,
        environment=settings.app_env,
        version=settings.app_version,
    )
