from __future__ import annotations

from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from wasl.infrastructure.config import get_settings
from wasl.infrastructure.persistence.unit_of_work import UnitOfWork, get_uow
from wasl.modules.identity.application.handlers import AuthService
from wasl.modules.identity.domain.entities import Architect
from wasl.shared.kernel.exceptions import AuthenticationError

bearer_scheme = HTTPBearer(auto_error=False)


def build_auth_service(request: Request, uow: UnitOfWork) -> AuthService:
    return AuthService(
        repo=uow.architects,
        hasher=request.app.state.password_hasher,
        tokens=request.app.state.token_service,
    )


async def get_optional_architect(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    uow: UnitOfWork = Depends(get_uow),
) -> Architect | None:
    """Resolve the caller when a token is supplied; honour WASL_REQUIRE_AUTH for strict mode."""
    settings = get_settings()
    if credentials is None or credentials.scheme.lower() != "bearer":
        if settings.require_auth:
            raise AuthenticationError("Authentication required.")
        return None

    service = build_auth_service(request, uow)
    return await service.resolve_token(credentials.credentials)


async def get_current_architect(
    architect: Architect | None = Depends(get_optional_architect),
) -> Architect:
    if architect is None:
        raise AuthenticationError("Authentication required.")
    return architect
