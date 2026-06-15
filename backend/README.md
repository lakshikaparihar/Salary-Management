# Backend

FastAPI backend for the Salary Management application.

## Local Setup

### Install dependencies
```cmd
cd backend
python -m venv .venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

### Database Setup

A `docker-compose.yml` is included for local PostgreSQL. Credentials match `backend/.env.example`:

```cmd
docker compose up -d
cd backend
copy .env.example .env
alembic upgrade head
```

You can also point `DATABASE_URL` in `.env` at any existing PostgreSQL instance.


### Start the API:

```cmd
uvicorn app.main:app --reload
```

### Swagger:

```text
Swagger UI (recommended):   GET http://localhost:8000/docs
ReDoc UI:     GET http://localhost:8000/redoc
OpenAPI JSON: GET http://localhost:8000/openapi.json
```

## Database Migrations

Alembic reads `DATABASE_URL` from `.env` via `app.core.config`.

```powershell
# Apply all pending migrations
alembic upgrade head

# Create a new migration after model changes
alembic revision --autogenerate -m "describe change"

# Roll back one migration
alembic downgrade -1
```

## Structure

```text
app/
  api/
    employees/
    departments/
    countries/
  core/
    config.py      # pydantic-settings (DATABASE_URL, CORS, etc.)
    database.py    # SQLAlchemy engine, session, get_db dependency
  models/
    base.py
    country.py
    department.py
    employee.py
alembic/
  versions/
tests/
```

The API folders intentionally match the three main database tables so the backend is easy to review.
