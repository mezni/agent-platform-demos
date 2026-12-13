from __future__ import annotations

from fastapi import APIRouter, Depends, Request, Response, status

from wasl.infrastructure.persistence.unit_of_work import UnitOfWork, get_uow
from wasl.modules.identity.application.commands import (
    LoginCommand,
    RegisterArchitectCommand,
)
from wasl.modules.identity.domain.entities import Architect
from wasl.modules.identity.presentation.dependencies import (
    build_auth_service,
    get_current_architect,
)
from wasl.modules.identity.presentation.schemas import (
    ArchitectResponse,
    LoginRequest,
    LoginResponse,
    RegisterRequest,
)

router = APIRouter(prefix="/api/v1/auth", tags=["identity"])


@router.post("/login", response_model=LoginResponse)
async def login(
    body: LoginRequest,
    request: Request,
    uow: UnitOfWork = Depends(get_uow),
) -> LoginResponse:
    service = build_auth_service(request, uow)
    tokens, architect = await service.login(LoginCommand(email=body.email, password=body.password))
    return LoginResponse(
        access_token=tokens.access_token,
        token_type=tokens.token_type,
        architect=ArchitectResponse.from_domain(architect),
    )


@router.post(
    "/register",
    response_model=ArchitectResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    body: RegisterRequest,
    request: Request,
    uow: UnitOfWork = Depends(get_uow),
) -> ArchitectResponse:
    service = build_auth_service(request, uow)
    architect = await service.register(
        RegisterArchitectCommand(email=body.email, name=body.name, password=body.password)
    )
    uow.track(architect)
    await uow.commit()
    return ArchitectResponse.from_domain(architect)


@router.get("/me", response_model=ArchitectResponse)
async def me(architect: Architect = Depends(get_current_architect)) -> ArchitectResponse:
    return ArchitectResponse.from_domain(architect)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout() -> Response:
    # Tokens are stateless; the client discards them. Kept for a symmetrical API.
    return Response(status_code=status.HTTP_204_NO_CONTENT)
