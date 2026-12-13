from __future__ import annotations

from uuid import UUID

from wasl.modules.identity.application.commands import (
    LoginCommand,
    RegisterArchitectCommand,
)
from wasl.modules.identity.application.ports import (
    ArchitectRepositoryPort,
    PasswordHasherPort,
    TokenPair,
    TokenServicePort,
)
from wasl.modules.identity.domain.entities import Architect
from wasl.shared.kernel.exceptions import (
    AuthenticationError,
    ConflictError,
    DomainValidationError,
    NotFoundError,
)


class AuthService:
    """Credential verification plus token issuance for architects."""

    def __init__(
        self,
        repo: ArchitectRepositoryPort,
        hasher: PasswordHasherPort,
        tokens: TokenServicePort,
    ) -> None:
        self._repo = repo
        self._hasher = hasher
        self._tokens = tokens

    async def login(self, cmd: LoginCommand) -> tuple[TokenPair, Architect]:
        architect = await self._repo.get_by_email(cmd.email.strip().lower())
        if architect is None or not self._hasher.verify(cmd.password, architect.password_hash):
            raise AuthenticationError("Invalid email or password.")
        return TokenPair(access_token=self._tokens.create_token(architect.id)), architect

    async def register(self, cmd: RegisterArchitectCommand) -> Architect:
        if len(cmd.password or "") < 8:
            raise DomainValidationError("Password must be at least 8 characters.")
        existing = await self._repo.get_by_email(cmd.email.strip().lower())
        if existing is not None:
            raise ConflictError("An architect with this email already exists.")

        architect = Architect.register(
            email=cmd.email,
            name=cmd.name,
            password_hash=self._hasher.hash(cmd.password),
            role=cmd.role,
        )
        await self._repo.save(architect)
        return architect

    async def resolve_token(self, token: str) -> Architect:
        architect_id = self._tokens.decode_token(token)
        architect = await self._repo.get_by_id(architect_id)
        if architect is None:
            raise AuthenticationError("Session is no longer valid.")
        return architect

    async def current_architect(self, architect_id: UUID) -> Architect:
        architect = await self._repo.get_by_id(architect_id)
        if architect is None:
            raise NotFoundError("Architect not found.")
        return architect
