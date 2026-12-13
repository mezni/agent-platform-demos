from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID


@dataclass(frozen=True)
class CaptureRequirementCmd:
    project_id: UUID
    title: str
    category: str = "Functional"
    priority: str = "Must"
    story: str = ""
    acceptance_criteria: list[str] = field(default_factory=list)
    code: str = ""


@dataclass(frozen=True)
class UpdateRequirementCmd:
    project_id: UUID
    requirement_id: UUID
    title: str | None = None
    category: str | None = None
    priority: str | None = None
    story: str | None = None
    acceptance_criteria: list[str] | None = None


@dataclass(frozen=True)
class CycleStatusCmd:
    project_id: UUID
    requirement_id: UUID


@dataclass(frozen=True)
class DeleteRequirementCmd:
    project_id: UUID
    requirement_id: UUID
