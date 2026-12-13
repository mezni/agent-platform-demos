from __future__ import annotations

from uuid import UUID

from sqlalchemy import delete, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from wasl.modules.projects.domain.entities import (
    BusinessContext,
    KPIMetric,
    Project,
)
from wasl.modules.projects.infrastructure.models import ProjectModel


def _context_to_dict(context: BusinessContext) -> dict:
    return {
        "problem_statement": context.problem_statement,
        "stakeholders": context.stakeholders,
        "in_scope": context.in_scope,
        "out_of_scope": context.out_of_scope,
        "risks": context.risks,
        "kpis": [
            {
                "id": kpi.id,
                "metric": kpi.metric,
                "baseline": kpi.baseline,
                "target": kpi.target,
            }
            for kpi in context.kpis
        ],
    }


def _context_from_dict(raw: dict | None) -> BusinessContext:
    data = raw or {}
    return BusinessContext(
        problem_statement=str(data.get("problem_statement", "")),
        stakeholders=str(data.get("stakeholders", "")),
        in_scope=str(data.get("in_scope", "")),
        out_of_scope=str(data.get("out_of_scope", "")),
        risks=str(data.get("risks", "")),
        kpis=[
            KPIMetric(
                id=str(item.get("id", "")),
                metric=str(item.get("metric", "")),
                baseline=str(item.get("baseline", "")),
                target=str(item.get("target", "")),
            )
            for item in data.get("kpis", [])
            if isinstance(item, dict)
        ],
    )


def _to_domain(model: ProjectModel) -> Project:
    return Project(
        id=model.id,
        name=model.name,
        code=model.code,
        archetype=model.archetype,
        owner=model.owner,
        target_window=model.target_window,
        summary=model.summary,
        context=_context_from_dict(model.context),
    )


class PostgresProjectRepository:
    """SQLAlchemy adapter for the project aggregate (portable across PG and SQLite)."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, project_id: UUID) -> Project | None:
        model = await self._session.get(ProjectModel, project_id)
        return _to_domain(model) if model else None

    async def get_by_code(self, code: str) -> Project | None:
        result = await self._session.execute(
            select(ProjectModel).where(ProjectModel.code == code.lower())
        )
        model = result.scalar_one_or_none()
        return _to_domain(model) if model else None

    async def list_all(self, search: str | None = None) -> list[Project]:
        statement = select(ProjectModel).order_by(ProjectModel.created_at.desc())
        if search and search.strip():
            term = f"%{search.strip().lower()}%"
            statement = statement.where(
                or_(
                    ProjectModel.name.ilike(term),
                    ProjectModel.code.ilike(term),
                    ProjectModel.owner.ilike(term),
                )
            )
        result = await self._session.execute(statement)
        return [_to_domain(model) for model in result.scalars().all()]

    async def save(self, project: Project) -> None:
        model = await self._session.get(ProjectModel, project.id)
        if model is None:
            model = ProjectModel(id=project.id)
            self._session.add(model)
        model.name = project.name
        model.code = project.code
        model.archetype = project.archetype
        model.owner = project.owner
        model.target_window = project.target_window
        model.summary = project.summary
        model.context = _context_to_dict(project.context)
        await self._session.flush()

    async def delete(self, project_id: UUID) -> None:
        await self._session.execute(delete(ProjectModel).where(ProjectModel.id == project_id))
