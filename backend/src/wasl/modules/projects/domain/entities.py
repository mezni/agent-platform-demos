from __future__ import annotations

from dataclasses import dataclass, field

from wasl.modules.projects.domain.events import (
    BusinessContextUpdated,
    ProjectCharterUpdated,
    ProjectCreated,
)
from wasl.modules.projects.domain.value_objects import (
    Archetype,
    ContextCompleteness,
    ProjectSlug,
)
from wasl.shared.kernel.entity import AggregateRoot
from wasl.shared.kernel.exceptions import DomainValidationError


@dataclass(frozen=True)
class KPIMetric:
    id: str
    metric: str
    baseline: str = ""
    target: str = ""

    @property
    def is_measurable(self) -> bool:
        return bool(self.metric.strip() and self.target.strip())


@dataclass
class BusinessContext:
    problem_statement: str = ""
    stakeholders: str = ""
    in_scope: str = ""
    out_of_scope: str = ""
    risks: str = ""
    kpis: list[KPIMetric] = field(default_factory=list)

    @classmethod
    def empty(cls) -> BusinessContext:
        return cls()

    def completeness(self) -> ContextCompleteness:
        return ContextCompleteness.evaluate(
            problem_statement=self.problem_statement,
            stakeholders=self.stakeholders,
            in_scope=self.in_scope,
            out_of_scope=self.out_of_scope,
            risks=self.risks,
            kpis=sum(1 for kpi in self.kpis if kpi.metric.strip()),
        )

    def completeness_score(self) -> int:
        return self.completeness().score


@dataclass
class Project(AggregateRoot):
    name: str = ""
    code: str = ""
    archetype: str = ""
    owner: str = ""
    target_window: str = ""
    summary: str = ""
    context: BusinessContext = field(default_factory=BusinessContext)

    @classmethod
    def create(
        cls,
        *,
        name: str,
        code: str,
        archetype: str,
        owner: str,
        target_window: str,
        summary: str = "",
    ) -> Project:
        clean_name = (name or "").strip()
        if len(clean_name) < 2:
            raise DomainValidationError("Project name must be at least 2 characters.")
        if len(clean_name) > 160:
            raise DomainValidationError("Project name cannot exceed 160 characters.")

        slug = ProjectSlug.parse(code) if code.strip() else ProjectSlug.from_name(clean_name)
        parsed_archetype = Archetype.parse(archetype)

        clean_owner = (owner or "").strip()
        if not clean_owner:
            raise DomainValidationError("Project owner is required.")

        clean_window = (target_window or "").strip()
        if not clean_window:
            raise DomainValidationError("Target delivery window is required.")

        project = cls(
            name=clean_name,
            code=str(slug),
            archetype=parsed_archetype.value,
            owner=clean_owner,
            target_window=clean_window,
            summary=(summary or "").strip(),
        )
        project.record_event(
            ProjectCreated(project_id=project.id, code=project.code, name=project.name)
        )
        return project

    def update_charter(
        self,
        *,
        name: str,
        archetype: str,
        owner: str,
        target_window: str,
        summary: str,
    ) -> None:
        clean_name = (name or "").strip()
        if len(clean_name) < 2:
            raise DomainValidationError("Project name must be at least 2 characters.")
        if not (owner or "").strip():
            raise DomainValidationError("Project owner is required.")
        if not (target_window or "").strip():
            raise DomainValidationError("Target delivery window is required.")

        self.name = clean_name
        self.archetype = Archetype.parse(archetype).value
        self.owner = owner.strip()
        self.target_window = target_window.strip()
        self.summary = (summary or "").strip()
        self.record_event(ProjectCharterUpdated(project_id=self.id, name=self.name))

    def update_context(self, context: BusinessContext) -> None:
        self.context = context
        self.record_event(
            BusinessContextUpdated(
                project_id=self.id,
                completeness=context.completeness_score(),
            )
        )

    @property
    def context_completeness(self) -> int:
        return self.context.completeness_score()

    def charter_completeness(self) -> int:
        checks = [
            bool(self.name.strip()),
            bool(self.code.strip()),
            bool(self.archetype.strip()),
            bool(self.owner.strip()),
            bool(self.target_window.strip()),
            bool(self.summary.strip()),
        ]
        return round((sum(checks) / len(checks)) * 100)
