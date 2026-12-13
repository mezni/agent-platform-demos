from __future__ import annotations

from typing import Protocol
from uuid import UUID

from wasl.modules.projects.domain.entities import Project


class ProjectRepositoryPort(Protocol):
    async def get_by_id(self, project_id: UUID) -> Project | None: ...

    async def get_by_code(self, code: str) -> Project | None: ...

    async def list_all(self, search: str | None = None) -> list[Project]: ...

    async def save(self, project: Project) -> None: ...

    async def delete(self, project_id: UUID) -> None: ...
