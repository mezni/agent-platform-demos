from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID

from wasl.shared.events.bus import DomainEvent


@dataclass(frozen=True)
class ProjectCreated(DomainEvent):
    project_id: UUID | None = field(default=None)
    code: str = ""
    name: str = ""


@dataclass(frozen=True)
class ProjectCharterUpdated(DomainEvent):
    project_id: UUID | None = field(default=None)
    name: str = ""


@dataclass(frozen=True)
class BusinessContextUpdated(DomainEvent):
    project_id: UUID | None = field(default=None)
    completeness: int = 0
