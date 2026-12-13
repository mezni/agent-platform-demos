# Wasl Studio

Modular monolith architecture platform for architecture specification and decision making.

## Architecture

This project follows a **modular monolith** pattern with three main modules:

- **identity** — Authentication and architect management
- **projects** — Project charter, business context, and KPI metrics (Steps 1-2)
- **requirements** — Requirements ledger with MoSCoW prioritization and status lifecycle (Step 3)

Each module implements hexagonal architecture (domain ← application ← presentation with infrastructure implementing ports).

## Available Scripts

### Backend (`backend/`)

```bash
# Install dependencies
uv sync

# Run development server
uv run uvicorn src.wasl.main:app --reload

# Run tests
uv run pytest

# Lint code
uv run ruff check .

# Create migration
uv run alembic migration "descriptive_name"

# Apply migrations
uv run alembic upgrade head
```

### Frontend (`frontend/`)

```bash
# Install dependencies
uv run sync  # or: npm install / yarn

# Development server
uv run dev  # or: npm run dev / yarn dev

# Build for production
uv run build  # or: npm run build / yarn build
```

### Full Project

```bash
# Start everything (using uvicorn + vite)
# Backend: http://127.0.0.1:8000
# Frontend:  http://127.0.0.1:5173

# Or use the provided docker-compose if available
```

## Module Structure

Each module follows the same pattern:

```
modules/<module_name>/
├── domain/          # Aggregates, value objects, events
├── application/     # Commands, handlers, ports (CQRS)
├── infrastructure/  # SQLAlchemy models, repositories
└── presentation/    # FastAPI routers, Pydantic schemas
```

## Technology Stack

- **Backend**: FastAPI, SQLAlchemy 2.x (async), Pydantic v2, Alemic, asyncpg
- **Frontend**: React 18, Vite, TypeScript, Zustand, TanStack Query
- **Styling**: Tailwind CSS (via Vite), Phosphor/Lucide icons
- **Testing**: pytest, pytest-asyncio, httpx
- **Linting**: ruff
- **Package Manager**: uv