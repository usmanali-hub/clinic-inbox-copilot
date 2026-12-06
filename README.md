# Clinic Inbox Copilot

Initial FastAPI backend foundation for **Clinic Inbox Copilot**, an AI email assistant portfolio project for a medical practice admin inbox (using synthetic/fake data only).

## Project Structure

```text
clinic-inbox-copilot/
├── .env                # Local environment variables (git-ignored)
├── .env.example        # Safe placeholder template for environment variables
├── .gitignore          # Excludes .env, .venv, and Python cache files
├── README.md           # Setup, run, and verification instructions
├── RULES.md            # Project engineering and safety rules
├── requirements.txt    # Pinned Python dependencies
├── docs/
│   └── design.md       # Initial architectural decisions
└── app/
    ├── __init__.py     # Package marker
    ├── config.py       # Settings loader using python-dotenv
    └── main.py         # FastAPI app with GET /health
```

## Prerequisites

- Windows with PowerShell
- Python 3.13 (64-bit) available via the Python Launcher (`py -3.13`)
- Git

## Setup (Windows PowerShell)

1. Open PowerShell inside the repository root (`$HOME\Documents\clinic-inbox-copilot`).

2. Create the Python 3.13 virtual environment:

   ```powershell
   py -3.13 -m venv .venv
   ```

3. Activate the virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install pinned dependencies inside `.venv`:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Ensure `.env` exists locally (copy `.env.example` if needed):

   ```powershell
   Copy-Item .env.example .env
   ```

## Running the Application

With `.venv` activated, start FastAPI using Uvicorn:

```powershell
uvicorn app.main:app --reload
```

Or run on the explicit host and port:

```powershell
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

## Testing `/health`

In a separate PowerShell window:

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:8000/health
```

Expected JSON response:

```json
{
  "status": "ok",
  "app": "clinic-inbox-copilot",
  "environment": "development",
  "version": "0.1.0"
}
```
