from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID

from wasl.shared.events.bus import DomainEvent


@dataclass(frozen=True)
class RequirementCaptured(DomainEvent):
    requirement_id: UUID | None = field(default=None)
    project_id: UUID | None = field(default=None)
    code: str = ""
    title: str = ""


@dataclass(frozen=True)
class RequirementUpdated(DomainEvent):
    requirement_id: UUID | None = field(default=None)
    approval_reset: bool = False


@dataclass(frozen=True)
class RequirementStatusChanged(DomainEvent):
    requirement_id: UUID | None = field(default=None)
    from_status: str = ""
    to_status: str = ""


@dataclass(frozen=True)
class RequirementApproved(DomainEvent):
    requirement_id: UUID | None = field(default=None)
    code: str = ""


@dataclass(frozen=True)
class RequirementDeleted(DomainEvent):
    requirement_id: UUID | None = field(default=None)
    code: str = ""
