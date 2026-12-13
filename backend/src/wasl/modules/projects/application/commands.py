from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID

from wasl.modules.projects.domain.entities import KPIMetric


@dataclass(frozen=True)
class CreateProjectCmd:
    name: str
    code: str
    archetype: str
    owner: str
    target_window: str
    summary: str = ""


@dataclass(frozen=True)
class UpdateProjectCharterCmd:
    project_id: UUID
    name: str
    archetype: str
    owner: str
    target_window: str
    summary: str = ""


@dataclass(frozen=True)
class UpdateBusinessContextCmd:
    project_id: UUID
    problem_statement: str = ""
    stakeholders: str = ""
    in_scope: str = ""
    out_of_scope: str = ""
    risks: str = ""
    kpis: list[KPIMetric] = field(default_factory=list)
