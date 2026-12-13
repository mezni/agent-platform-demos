from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from wasl.modules.projects.domain.entities import BusinessContext, KPIMetric, Project
from wasl.modules.projects.domain.value_objects import Archetype

ARCHETYPE_LABELS = {archetype.value: archetype.label for archetype in Archetype}


class KPIPayload(BaseModel):
    id: str = ""
    metric: str = ""
    baseline: str = ""
    target: str = ""

    def to_domain(self) -> KPIMetric:
        return KPIMetric(
            id=self.id,
            metric=self.metric,
            baseline=self.baseline,
            target=self.target,
        )


class ContextPayload(BaseModel):
    problem_statement: str = ""
    stakeholders: str = ""
    in_scope: str = ""
    out_of_scope: str = ""
    risks: str = ""
    kpis: list[KPIPayload] = Field(default_factory=list)

    @classmethod
    def from_domain(cls, context: BusinessContext) -> ContextPayload:
        return cls(
            problem_statement=context.problem_statement,
            stakeholders=context.stakeholders,
            in_scope=context.in_scope,
            out_of_scope=context.out_of_scope,
            risks=context.risks,
            kpis=[
                KPIPayload(
                    id=kpi.id,
                    metric=kpi.metric,
                    baseline=kpi.baseline,
                    target=kpi.target,
                )
                for kpi in context.kpis
            ],
        )


class CreateProjectRequest(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    code: str = Field(default="", max_length=64)
    archetype: str = Field(default="greenfield")
    owner: str = Field(min_length=1, max_length=120)
    target_window: str = Field(min_length=1, max_length=64)
    summary: str = Field(default="", max_length=2000)


class UpdateProjectRequest(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    archetype: str
    owner: str = Field(min_length=1, max_length=120)
    target_window: str = Field(min_length=1, max_length=64)
    summary: str = Field(default="", max_length=2000)


class UpdateContextRequest(BaseModel):
    problem_statement: str = ""
    stakeholders: str = ""
    in_scope: str = ""
    out_of_scope: str = ""
    risks: str = ""
    kpis: list[KPIPayload] = Field(default_factory=list)


class ProjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    code: str
    archetype: str
    archetype_label: str
    owner: str
    target_window: str
    summary: str
    context: ContextPayload
    context_completeness: int
    charter_completeness: int
    requirements_total: int = 0
    requirements_approved: int = 0

    @classmethod
    def from_domain(
        cls,
        project: Project,
        *,
        requirements_total: int = 0,
        requirements_approved: int = 0,
    ) -> ProjectResponse:
        return cls(
            id=project.id,
            name=project.name,
            code=project.code,
            archetype=project.archetype,
            archetype_label=ARCHETYPE_LABELS.get(project.archetype, project.archetype),
            owner=project.owner,
            target_window=project.target_window,
            summary=project.summary,
            context=ContextPayload.from_domain(project.context),
            context_completeness=project.context_completeness,
            charter_completeness=project.charter_completeness(),
            requirements_total=requirements_total,
            requirements_approved=requirements_approved,
        )


class ReadinessResponse(BaseModel):
    project_id: UUID
    charter_percent: int
    context_percent: int
    requirements_percent: int
    requirements_total: int
    requirements_approved: int
    overall_percent: int
