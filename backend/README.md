# Backend

FastAPI backend for the Salary Management application.

## Local Setup

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
copy .env.example .env
uvicorn app.main:app --reload
```

Health check:

```text
GET http://localhost:8000/health
```

## Structure

```text
app/
  api/
    employees/
    departments/
    countries/
  core/
  models/
tests/
```

The API folders intentionally match the three main database tables so the backend is easy to review.
