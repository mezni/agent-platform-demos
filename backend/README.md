# Wasl Studio Backend

## Overview

Modular monolith architecture with FastAPI, SQLAlchemy, and Pydantic v2.
Modules: identity, projects, requirements.

## Prerequisites

- Python 3.11+
- UV package manager (or pip/poetry)
- PostgreSQL (or SQLite for development)

## Installation

```bash
# Install dependencies
uv sync

# Or with pip
pip install -r requirements.txt
```

## Configuration

Copy the example environment file and adjust as needed:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```
DATABASE_URL=postgresql+asyncpg://user:pass@localhost/wasl_studio
SECRET_KEY=your-secret-key
ENVIRONMENT=development
AUTO_CREATE_TABLES=true
SEED_DEMO=false
```

## Running the Backend

```bash
# Development mode with auto-reload
uv run uvicorn src.wasl.main:app --reload

# Or directly with Python
python -m uvicorn src.wasl.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

### Health Check

```
GET /health
```

### API Documentation

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Testing

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=wasl

# Specific test file
uv run pytest tests/test_projects.py
```

## Database Migrations

```bash
# Create a new migration
uv run alembic migration "descriptive_name"

# Apply migrations
uv run alembic upgrade head

# Rollback
uv run alembic downgrade <revision>
```

## Project Structure

```
backend/
├── pyproject.toml
├── alembic/
│   ├── env.py
│   └── script.py.mako
├── src/
│   └── wasl/
│       ├── main.py          # FastAPI app entry point
│       ├── modules/         # Three modules: identity, projects, requirements
│       │   ├── identity/
│       │   ├── projects/
│       │   └── requirements/
│       ├── infrastructure/  # Database, persistence, storage, external services
│       └── shared/          # Kernel, events, contracts
└── README.md
```

## Development Notes

- Uses modular monolith pattern with hexagonal architecture (domain ← application ← presentation)
- Each module has: domain (entities/value_objects/events), application (commands/handlers/ports), infrastructure (SQLAlchemy models/repos), presentation (FastAPI routers/schemas)
- Unit of work pattern per request via `get_uow` dependency
- In-process event bus for domain events
- UUIDv7 for all aggregate roots