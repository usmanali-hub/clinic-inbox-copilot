"""Minimal application settings loaded from environment variables."""

from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"


def _parse_port(raw_port: str) -> int:
    """Parse and validate a TCP port number from environment configuration."""
    try:
        port = int(raw_port)
    except ValueError as exc:
        raise ValueError(f"PORT must be an integer, got {raw_port!r}.") from exc

    if not 1 <= port <= 65535:
        raise ValueError(f"PORT must be between 1 and 65535, got {port}.")
    return port


@dataclass(frozen=True)
class Settings:
    """Typed configuration container for the FastAPI application."""

    app_name: str
    app_env: str
    app_version: str
    host: str
    port: int


def load_settings(env_path: Path = ENV_FILE) -> Settings:
    """Load settings from the local .env file and process environment."""
    load_dotenv(dotenv_path=env_path)

    return Settings(
        app_name=os.getenv("APP_NAME", "clinic-inbox-copilot"),
        app_env=os.getenv("APP_ENV", "development"),
        app_version=os.getenv("APP_VERSION", "0.1.0"),
        host=os.getenv("HOST", "127.0.0.1"),
        port=_parse_port(os.getenv("PORT", "8000")),
    )


settings = load_settings()
