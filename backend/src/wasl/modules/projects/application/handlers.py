from __future__ import annotations

from uuid import UUID

from sqlalchemy.exc import IntegrityError

from wasl.infrastructure.persistence.unit_of_work import UnitOfWork
from wasl.modules.projects.application.commands import (
    CreateProjectCmd,
    UpdateBusinessContextCmd,
    UpdateProjectCharterCmd,
)
from wasl.modules.projects.domain.entities import BusinessContext, Project
from wasl.shared.contracts.project_contracts import ProjectSummary
from wasl.shared.kernel.exceptions import ConflictError, NotFoundError


class ProjectCommandHandler:
    """Application service for the project write side."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow
        self._repo = uow.projects

    async def create_project(self, cmd: CreateProjectCmd) -> Project:
        project = Project.create(
            name=cmd.name,
            code=cmd.code,
            archetype=cmd.archetype,
            owner=cmd.owner,
            target_window=cmd.target_window,
            summary=cmd.summary,
        )
        self._uow.track(project)
        await self._repo.save(project)
        await self._commit_or_conflict(project.code)
        return project

    async def update_charter(self, cmd: UpdateProjectCharterCmd) -> Project:
        project = await self._get_or_raise(cmd.project_id)
        project.update_charter(
            name=cmd.name,
            archetype=cmd.archetype,
            owner=cmd.owner,
            target_window=cmd.target_window,
            summary=cmd.summary,
        )
        self._uow.track(project)
        await self._repo.save(project)
        await self._uow.commit()
        return project

    async def update_business_context(self, cmd: UpdateBusinessContextCmd) -> Project:
        project = await self._get_or_raise(cmd.project_id)
        project.update_context(
            BusinessContext(
                problem_statement=cmd.problem_statement,
                stakeholders=cmd.stakeholders,
                in_scope=cmd.in_scope,
                out_of_scope=cmd.out_of_scope,
                risks=cmd.risks,
                kpis=list(cmd.kpis),
            )
        )
        self._uow.track(project)
        await self._repo.save(project)
        await self._uow.commit()
        return project

    async def delete_project(self, project_id: UUID) -> None:
        await self._get_or_raise(project_id)
        await self._repo.delete(project_id)
        await self._uow.commit()

    async def _get_or_raise(self, project_id: UUID) -> Project:
        project = await self._repo.get_by_id(project_id)
        if project is None:
            raise NotFoundError(f"Project {project_id} not found.")
        return project

    async def _commit_or_conflict(self, code: str) -> None:
        try:
            await self._uow.commit()
        except IntegrityError as exc:
            raise ConflictError(f"A project with code '{code}' already exists.") from exc


class ProjectQueryHandler:
    """Read side. Also satisfies the shared ProjectLookupPort contract."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow
        self._repo = uow.projects

    async def list_projects(self, search: str | None = None) -> list[Project]:
        return await self._repo.list_all(search=search)

    async def get_project(self, project_id: UUID) -> Project:
        project = await self._repo.get_by_id(project_id)
        if project is None:
            raise NotFoundError(f"Project {project_id} not found.")
        return project

    async def get_project_summary(self, project_id: UUID) -> ProjectSummary | None:
        project = await self._repo.get_by_id(project_id)
        if project is None:
            return None
        return ProjectSummary(
            id=project.id,
            name=project.name,
            code=project.code,
            archetype=project.archetype,
            owner=project.owner,
            target_window=project.target_window,
            summary=project.summary,
            context_completeness=project.context_completeness,
        )
