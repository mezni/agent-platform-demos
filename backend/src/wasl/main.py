from __future__ import annotations

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, Query, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse
from sqlalchemy.exc import IntegrityError

from wasl.infrastructure.config import Settings, get_settings
from wasl.infrastructure.database.base import Base
from wasl.infrastructure.database.seed import DEMO_EMAIL, seed_demo_data
from wasl.infrastructure.database.session import create_engine, create_session_factory
from wasl.infrastructure.external_services.event_dispatcher import build_default_dispatcher
from wasl.infrastructure.storage.spec_exporter import SpecExporter
from wasl.modules.identity.infrastructure import models as identity_models  # noqa: F401
from wasl.modules.identity.infrastructure.security import (
    HmacTokenService,
    ScryptPasswordHasher,
)
from wasl.modules.identity.presentation.router import router as identity_router
from wasl.modules.projects.infrastructure import models as project_models  # noqa: F401
from wasl.modules.projects.presentation.router import router as projects_router
from wasl.modules.requirements.infrastructure import (
    models as requirement_models,  # noqa: F401
)
from wasl.modules.requirements.presentation.router import router as requirements_router
from wasl.shared.kernel.exceptions import (
    AuthenticationError,
    ConflictError,
    DomainValidationError,
    NotFoundError,
)

logger = logging.getLogger("wasl")

ERROR_STATUS = {
    DomainValidationError: status.HTTP_422_UNPROCESSABLE_ENTITY,
    NotFoundError: status.HTTP_404_NOT_FOUND,
    ConflictError: status.HTTP_409_CONFLICT,
    AuthenticationError: status.HTTP_401_UNAUTHORIZED,
}


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        logging.basicConfig(
            level=logging.INFO if settings.environment == "development" else logging.WARNING,
            format="%(asctime)s %(levelname)s %(name)s %(message)s",
        )

        engine = create_engine(settings)
        session_factory = create_session_factory(engine)
        dispatcher = build_default_dispatcher()
        hasher = ScryptPasswordHasher()

        app.state.settings = settings
        app.state.engine = engine
        app.state.session_factory = session_factory
        app.state.event_dispatcher = dispatcher
        app.state.password_hasher = hasher
        app.state.token_service = HmacTokenService(
            settings.secret_key, settings.access_token_ttl_minutes
        )

        if settings.auto_create_tables:
            async with engine.begin() as connection:
                await connection.run_sync(Base.metadata.create_all)

        if settings.seed_demo:
            await seed_demo_data(session_factory, dispatcher, hasher)
            logger.info("Demo dataset ready (login %s / wasl1234)", DEMO_EMAIL)

        try:
            yield
        finally:
            await engine.dispose()

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description=(
            "Wasl Studio modular monolith. Modules: identity, projects, requirements. "
            "Every module keeps domain ← application ← presentation with infrastructure "
            "implementing the ports."
        ),
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(identity_router)
    app.include_router(projects_router)
    app.include_router(requirements_router)

    @app.get("/health", tags=["system"])
    async def health() -> dict[str, str]:
        return {"status": "ok", "environment": settings.environment}

    @app.get("/", include_in_schema=False)
    async def root() -> dict[str, str]:
        return {
            "name": settings.app_name,
            "docs": "/docs",
            "health": "/health",
        }

    @app.exception_handler(AuthenticationError)
    async def handle_authentication_error(
        _request: Request, exc: AuthenticationError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": str(exc)},
            headers={"WWW-Authenticate": "Bearer"},
        )

    @app.exception_handler(IntegrityError)
    async def handle_integrity_error(_request: Request, exc: IntegrityError) -> JSONResponse:
        logger.warning("Unhandled integrity error: %s", exc)
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": "The request conflicts with existing data."},
        )

    for error_type, status_code in ERROR_STATUS.items():
        if error_type is AuthenticationError:
            continue

        def _make_handler(code: int):
            async def _handler(_request: Request, exc: Exception) -> JSONResponse:
                return JSONResponse(status_code=code, content={"detail": str(exc)})

            return _handler

        app.add_exception_handler(error_type, _make_handler(status_code))

    return app


app = create_app()
