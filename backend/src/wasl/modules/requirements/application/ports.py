from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol
from uuid import UUID

from wasl.modules.requirements.domain.entities import RequirementItem


@dataclass(frozen=True)
class RequirementFilter:
    status: str | None = None
    category: str | None = None
    priority: str | None = None
    search: str | None = None


@dataclass(frozen=True)
class RequirementStats:
    total: int = 0
    approved: int = 0
    by_status: dict[str, int] = field(default_factory=dict)

    @property
    def approval_percent(self) -> int:
        return round((self.approved / self.total) * 100) if self.total else 0


class RequirementRepositoryPort(Protocol):
    async def get_by_id(self, requirement_id: UUID) -> RequirementItem | None: ...

    async def list_for_project(
        self, project_id: UUID, filters: RequirementFilter | None = None
    ) -> list[RequirementItem]: ...

    async def save(self, requirement: RequirementItem) -> None: ...

    async def delete(self, requirement_id: UUID) -> None: ...

    async def next_code(self, project_id: UUID, category: str) -> str: ...

    async def next_position(self, project_id: UUID) -> int: ...

    async def stats(self, project_id: UUID) -> tuple[int, int]: ...

    async def stats_detailed(self, project_id: UUID) -> RequirementStats: ...
