from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from wasl.infrastructure.persistence.unit_of_work import UnitOfWork, get_uow
from wasl.modules.identity.domain.entities import Architect
from wasl.modules.identity.presentation.dependencies import get_optional_architect
from wasl.modules.projects.application.commands import (
    CreateProjectCmd,
    UpdateBusinessContextCmd,
    UpdateProjectCharterCmd,
)
from wasl.modules.projects.application.handlers import (
    ProjectCommandHandler,
    ProjectQueryHandler,
)
from wasl.modules.projects.domain.entities import Project
from wasl.modules.projects.presentation.schemas import (
    CreateProjectRequest,
    ProjectResponse,
    ReadinessResponse,
    UpdateContextRequest,
    UpdateProjectRequest,
)

router = APIRouter(prefix="/api/v1/projects", tags=["projects"])


def _response(project: Project, total: int = 0, approved: int = 0) -> ProjectResponse:
    return ProjectResponse.from_domain(
        project, requirements_total=total, requirements_approved=approved
    )


@router.get("", response_model=list[ProjectResponse])
async def list_projects(
    search: str | None = Query(default=None, max_length=120),
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> list[ProjectResponse]:
    projects = await ProjectQueryHandler(uow).list_projects(search=search)
    return [_response(project) for project in projects]


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    body: CreateProjectRequest,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> ProjectResponse:
    project = await ProjectCommandHandler(uow).create_project(
        CreateProjectCmd(**body.model_dump())
    )
    return _response(project)


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    project_id: UUID,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> ProjectResponse:
    project = await ProjectQueryHandler(uow).get_project(project_id)
    total, approved = await uow.requirements.stats(project_id)
    return _response(project, total, approved)


@router.patch("/{project_id}", response_model=ProjectResponse)
async def update_project_charter(
    project_id: UUID,
    body: UpdateProjectRequest,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> ProjectResponse:
    project = await ProjectCommandHandler(uow).update_charter(
        UpdateProjectCharterCmd(project_id=project_id, **body.model_dump())
    )
    return _response(project)


@router.put("/{project_id}/context", response_model=ProjectResponse)
async def update_business_context(
    project_id: UUID,
    body: UpdateContextRequest,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> ProjectResponse:
    project = await ProjectCommandHandler(uow).update_business_context(
        UpdateBusinessContextCmd(
            project_id=project_id,
            problem_statement=body.problem_statement,
            stakeholders=body.stakeholders,
            in_scope=body.in_scope,
            out_of_scope=body.out_of_scope,
            risks=body.risks,
            kpis=[kpi.to_domain() for kpi in body.kpis],
        )
    )
    return _response(project)


@router.get("/{project_id}/readiness", response_model=ReadinessResponse)
async def get_readiness(
    project_id: UUID,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> ReadinessResponse:
    project = await ProjectQueryHandler(uow).get_project(project_id)
    total, approved = await uow.requirements.stats(project_id)
    requirements_percent = round((approved / total) * 100) if total else 0
    charter_percent = project.charter_completeness()
    context_percent = project.context_completeness
    overall = round((charter_percent + context_percent + requirements_percent) / 3)

    return ReadinessResponse(
        project_id=project.id,
        charter_percent=charter_percent,
        context_percent=context_percent,
        requirements_percent=requirements_percent,
        requirements_total=total,
        requirements_approved=approved,
        overall_percent=overall,
    )
