from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol
from uuid import UUID

from wasl.modules.identity.domain.entities import Architect


class ArchitectRepositoryPort(Protocol):
    async def get_by_id(self, architect_id: UUID) -> Architect | None: ...

    async def get_by_email(self, email: str) -> Architect | None: ...

    async def count(self) -> int: ...

    async def save(self, architect: Architect) -> None: ...


class PasswordHasherPort(Protocol):
    def hash(self, password: str) -> str: ...

    def verify(self, password: str, password_hash: str) -> bool: ...


class TokenServicePort(Protocol):
    def create_token(self, architect_id: UUID) -> str: ...

    def decode_token(self, token: str) -> UUID: ...


@dataclass(frozen=True)
class TokenPair:
    access_token: str
    token_type: str = "bearer"
