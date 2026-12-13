from __future__ import annotations

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from wasl.modules.identity.domain.entities import Architect
from wasl.modules.identity.infrastructure.models import ArchitectModel


def _to_domain(model: ArchitectModel) -> Architect:
    return Architect(
        id=model.id,
        email=model.email,
        name=model.name,
        role=model.role,
        password_hash=model.password_hash,
        avatar_color=model.avatar_color,
    )


class PostgresArchitectRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, architect_id: UUID) -> Architect | None:
        model = await self._session.get(ArchitectModel, architect_id)
        return _to_domain(model) if model else None

    async def get_by_email(self, email: str) -> Architect | None:
        result = await self._session.execute(
            select(ArchitectModel).where(ArchitectModel.email == email.lower())
        )
        model = result.scalar_one_or_none()
        return _to_domain(model) if model else None

    async def count(self) -> int:
        result = await self._session.execute(select(func.count()).select_from(ArchitectModel))
        return int(result.scalar_one())

    async def save(self, architect: Architect) -> None:
        model = await self._session.get(ArchitectModel, architect.id)
        if model is None:
            model = ArchitectModel(id=architect.id)
            self._session.add(model)
        model.email = architect.email
        model.name = architect.name
        model.role = architect.role
        model.password_hash = architect.password_hash
        model.avatar_color = architect.avatar_color
        await self._session.flush()
