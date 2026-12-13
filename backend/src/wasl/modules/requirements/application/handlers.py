from __future__ import annotations

from uuid import UUID

from wasl.infrastructure.persistence.unit_of_work import UnitOfWork
from wasl.modules.requirements.application.commands import (
    CaptureRequirementCmd,
    CycleStatusCmd,
    DeleteRequirementCmd,
    UpdateRequirementCmd,
)
from wasl.modules.requirements.application.ports import RequirementFilter, RequirementStats
from wasl.modules.requirements.domain.entities import RequirementItem
from wasl.modules.requirements.domain.events import RequirementDeleted
from wasl.modules.requirements.domain.value_objects import RequirementCategory
from wasl.shared.contracts.project_contracts import ProjectLookupPort
from wasl.shared.kernel.exceptions import NotFoundError


class RequirementCommandHandler:
    def __init__(self, uow: UnitOfWork, projects: ProjectLookupPort) -> None:
        self._uow = uow
        self._repo = uow.requirements
        self._projects = projects

    async def capture_requirement(self, cmd: CaptureRequirementCmd) -> RequirementItem:
        await self._ensure_project(cmd.project_id)
        category = RequirementCategory.parse(cmd.category)
        code = cmd.code.strip().upper() or await self._repo.next_code(
            cmd.project_id, category.value
        )
        position = await self._repo.next_position(cmd.project_id)

        item = RequirementItem.capture(
            project_id=cmd.project_id,
            code=code,
            title=cmd.title,
            category=category.value,
            priority=cmd.priority,
            story=cmd.story,
            acceptance_criteria=cmd.acceptance_criteria,
            position=position,
        )
        self._uow.track(item)
        await self._repo.save(item)
        await self._uow.commit()
        return item

    async def update_requirement(self, cmd: UpdateRequirementCmd) -> RequirementItem:
        item = await self._get_scoped(cmd.project_id, cmd.requirement_id)
        item.update(
            title=cmd.title,
            category=cmd.category,
            priority=cmd.priority,
            story=cmd.story,
            acceptance_criteria=cmd.acceptance_criteria,
        )
        self._uow.track(item)
        await self._repo.save(item)
        await self._uow.commit()
        return item

    async def cycle_status(self, cmd: CycleStatusCmd) -> RequirementItem:
        item = await self._get_scoped(cmd.project_id, cmd.requirement_id)
        item.cycle_status()
        self._uow.track(item)
        await self._repo.save(item)
        await self._uow.commit()
        return item

    async def delete_requirement(self, cmd: DeleteRequirementCmd) -> None:
        item = await self._get_scoped(cmd.project_id, cmd.requirement_id)
        item.record_event(RequirementDeleted(requirement_id=item.id, code=item.code))
        self._uow.track(item)
        await self._repo.delete(item.id)
        await self._uow.commit()

    async def _ensure_project(self, project_id: UUID) -> None:
        summary = await self._projects.get_project_summary(project_id)
        if summary is None:
            raise NotFoundError(f"Project {project_id} not found.")

    async def _get_scoped(self, project_id: UUID, requirement_id: UUID) -> RequirementItem:
        await self._ensure_project(project_id)
        item = await self._repo.get_by_id(requirement_id)
        if item is None or item.project_id != project_id:
            raise NotFoundError(f"Requirement {requirement_id} not found in this project.")
        return item


class RequirementQueryHandler:
    def __init__(self, uow: UnitOfWork, projects: ProjectLookupPort) -> None:
        self._uow = uow
        self._repo = uow.requirements
        self._projects = projects

    async def list_requirements(
        self,
        project_id: UUID,
        filters: RequirementFilter | None = None,
    ) -> list[RequirementItem]:
        summary = await self._projects.get_project_summary(project_id)
        if summary is None:
            raise NotFoundError(f"Project {project_id} not found.")
        return await self._repo.list_for_project(project_id, filters)

    async def get_requirement(self, project_id: UUID, requirement_id: UUID) -> RequirementItem:
        await self._ensure_project(project_id)
        item = await self._repo.get_by_id(requirement_id)
        if item is None or item.project_id != project_id:
            raise NotFoundError(f"Requirement {requirement_id} not found in this project.")
        return item

    async def get_stats(self, project_id: UUID) -> RequirementStats:
        await self._ensure_project(project_id)
        return await self._repo.stats_detailed(project_id)

    async def _ensure_project(self, project_id: UUID) -> None:
        summary = await self._projects.get_project_summary(project_id)
        if summary is None:
            raise NotFoundError(f"Project {project_id} not found.")
