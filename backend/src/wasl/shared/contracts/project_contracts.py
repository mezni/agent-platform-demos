from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol
from uuid import UUID


@dataclass(frozen=True)
class ProjectSummary:
    """Read-only project view shared with other modules (no ORM leakage)."""

    id: UUID
    name: str
    code: str
    archetype: str
    owner: str
    target_window: str
    summary: str
    context_completeness: int


class ProjectLookupPort(Protocol):
    async def get_project_summary(self, project_id: UUID) -> ProjectSummary | None:
        """Return a project summary or None when it does not exist."""
        ...
