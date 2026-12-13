from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from wasl.modules.identity.domain.entities import Architect


class LoginRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=1, max_length=128)


class RegisterRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    name: str = Field(min_length=2, max_length=120)
    password: str = Field(min_length=8, max_length=128)


class ArchitectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    email: str
    name: str
    role: str
    avatar_color: str
    initials: str

    @classmethod
    def from_domain(cls, architect: Architect) -> ArchitectResponse:
        return cls(
            id=architect.id,
            email=architect.email,
            name=architect.name,
            role=architect.role,
            avatar_color=architect.avatar_color,
            initials=architect.initials,
        )


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime | None = None
    architect: ArchitectResponse
