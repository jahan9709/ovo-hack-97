# OVO Hack 48

Project setup for OVO Hack 48 (FastAPI + Anthropic SDK). Features are built during the event.

## Run

```powershell
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Open http://localhost:8000

## Claude credentials

`ant auth login` (browser sign-in), or copy `.env.example` to `.env` and set `ANTHROPIC_API_KEY`.

## Test

```powershell
pytest -q
```
