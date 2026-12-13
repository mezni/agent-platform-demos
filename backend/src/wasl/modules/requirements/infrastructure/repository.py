from __future__ import annotations

from uuid import UUID

from sqlalchemy import delete, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from wasl.modules.requirements.application.ports import (
    RequirementFilter,
    RequirementStats,
)
from wasl.modules.requirements.domain.entities import (
    AcceptanceCriterion,
    RequirementItem,
)
from wasl.modules.requirements.domain.value_objects import (
    RequirementCategory,
    RequirementStatus,
)
from wasl.modules.requirements.infrastructure.models import RequirementModel


def _criteria_to_json(criteria: list[AcceptanceCriterion]) -> list[dict]:
    return [{"id": criterion.id, "text": criterion.text} for criterion in criteria]


def _criteria_from_json(raw: list | None) -> list[AcceptanceCriterion]:
    criteria: list[AcceptanceCriterion] = []
    for entry in raw or []:
        if isinstance(entry, dict):
            criteria.append(
                AcceptanceCriterion(
                    id=str(entry.get("id", "")),
                    text=str(entry.get("text", "")),
                )
            )
        elif isinstance(entry, str):
            criteria.append(AcceptanceCriterion(text=entry))
    return criteria


def _to_domain(model: RequirementModel) -> RequirementItem:
    return RequirementItem(
        id=model.id,
        project_id=model.project_id,
        code=model.code,
        title=model.title,
        category=model.category,
        priority=model.priority,
        status=model.status,
        story=model.story,
        acceptance_criteria=_criteria_from_json(model.acceptance_criteria),
        position=model.position,
    )


class PostgresRequirementRepository:
    """SQLAlchemy adapter for the requirements ledger."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, requirement_id: UUID) -> RequirementItem | None:
        model = await self._session.get(RequirementModel, requirement_id)
        return _to_domain(model) if model else None

    async def list_for_project(
        self, project_id: UUID, filters: RequirementFilter | None = None
    ) -> list[RequirementItem]:
        statement = (
            select(RequirementModel)
            .where(RequirementModel.project_id == project_id)
            .order_by(RequirementModel.position, RequirementModel.code)
        )
        if filters:
            if filters.status:
                statement = statement.where(RequirementModel.status == filters.status)
            if filters.category:
                statement = statement.where(RequirementModel.category == filters.category)
            if filters.priority:
                statement = statement.where(RequirementModel.priority == filters.priority)
            if filters.search and filters.search.strip():
                term = f"%{filters.search.strip().lower()}%"
                statement = statement.where(
                    or_(
                        RequirementModel.title.ilike(term),
                        RequirementModel.story.ilike(term),
                        RequirementModel.code.ilike(term),
                    )
                )
        result = await self._session.execute(statement)
        return [_to_domain(model) for model in result.scalars().all()]

    async def save(self, requirement: RequirementItem) -> None:
        model = await self._session.get(RequirementModel, requirement.id)
        if model is None:
            model = RequirementModel(id=requirement.id)
            self._session.add(model)
        model.project_id = requirement.project_id
        model.code = requirement.code
        model.title = requirement.title
        model.category = requirement.category
        model.priority = requirement.priority
        model.status = requirement.status
        model.story = requirement.story
        model.acceptance_criteria = _criteria_to_json(requirement.acceptance_criteria)
        model.position = requirement.position
        await self._session.flush()

    async def delete(self, requirement_id: UUID) -> None:
        await self._session.execute(
            delete(RequirementModel).where(RequirementModel.id == requirement_id)
        )

    async def next_code(self, project_id: UUID, category: str) -> str:
        prefix = RequirementCategory.parse(category).code_prefix
        result = await self._session.execute(
            select(RequirementModel.code).where(
                RequirementModel.project_id == project_id,
                RequirementModel.code.like(f"{prefix}-%"),
            )
        )
        highest = 0
        for (code,) in result.all():
            suffix = code.split("-", 1)[-1]
            if suffix.isdigit():
                highest = max(highest, int(suffix))
        return f"{prefix}-{highest + 1:03d}"

    async def next_position(self, project_id: UUID) -> int:
        result = await self._session.execute(
            select(func.max(RequirementModel.position)).where(
                RequirementModel.project_id == project_id
            )
        )
        current = result.scalar_one_or_none()
        return int(current or 0) + 1

    async def stats(self, project_id: UUID) -> tuple[int, int]:
        total_result = await self._session.execute(
            select(func.count())
            .select_from(RequirementModel)
            .where(RequirementModel.project_id == project_id)
        )
        approved_result = await self._session.execute(
            select(func.count())
            .select_from(RequirementModel)
            .where(
                RequirementModel.project_id == project_id,
                RequirementModel.status == RequirementStatus.APPROVED.value,
            )
        )
        return int(total_result.scalar_one()), int(approved_result.scalar_one())

    async def stats_detailed(self, project_id: UUID) -> RequirementStats:
        result = await self._session.execute(
            select(RequirementModel.status, func.count())
            .where(RequirementModel.project_id == project_id)
            .group_by(RequirementModel.status)
        )
        by_status = {status: int(count) for status, count in result.all()}
        total = sum(by_status.values())
        approved = by_status.get(RequirementStatus.APPROVED.value, 0)
        return RequirementStats(total=total, approved=approved, by_status=by_status)
