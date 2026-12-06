# Architecture & Design Decisions

## 1. Scope of Initial Foundation

This initial milestone establishes only the runnable Python + FastAPI skeleton, local environment management, and health check endpoint (`GET /health`). External integrations (Gmail, Supabase, LLM calls, email processing pipelines, and UI dashboards) are intentionally excluded so each future feature can be added as a small, testable change.

## 2. Python Runtime & Dependency Management (`uv`)

- **Python 3.13 pinned via `.python-version`:** Pinned to `3.13` (running `3.13.17` in `.venv`) so the project does not fall back to the global default Python (`3.15`) and stays isolated in the git-ignored `.venv/`.
- **Managed with `uv` (`pyproject.toml` + `uv.lock`):** `pyproject.toml` defines the project metadata and pinned runtime dependencies, and `uv.lock` is committed to Git for reproducible environment syncing via `uv sync` and execution via `uv run`:
  - `fastapi==0.165.2` — Web API framework and Pydantic schema validation.
  - `uvicorn==0.55.0` — Plain ASGI server without `[standard]` optional extras to keep the initial setup lean and predictable on Windows.
  - `python-dotenv==1.2.4` — Loads local `.env` variables into the process environment.

## 3. Configuration & Secret Protection

- **`.gitignore` first:** Created before `.env` so local configuration and `.venv/` are never accidentally staged or committed.
- **`.env` vs `.env.example`:** `.env` holds local settings and future API secrets (untracked by Git), while `.env.example` documents expected keys using safe placeholder values only.
- **Simple settings loader (`app/config.py`):** Uses `python-dotenv` with `os.getenv` and a frozen `Settings` dataclass instead of extra configuration frameworks (`pydantic-settings`), keeping configuration explicit, typed, and easy to read.

## 4. API & Validation (`app/main.py`)

- **Pydantic response model:** `HealthResponse` validates the `GET /health` payload (`status`, `app`, `environment`, `version`), aligning with the project rule to validate inputs and outputs with Pydantic.
