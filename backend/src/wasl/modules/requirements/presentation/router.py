from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response, status

from wasl.infrastructure.persistence.unit_of_work import UnitOfWork, get_uow
from wasl.modules.identity.domain.entities import Architect
from wasl.modules.identity.presentation.dependencies import get_optional_architect
from wasl.modules.projects.application.handlers import ProjectQueryHandler
from wasl.modules.requirements.application.commands import (
    CaptureRequirementCmd,
    CycleStatusCmd,
    DeleteRequirementCmd,
    UpdateRequirementCmd,
)
from wasl.modules.requirements.application.handlers import (
    RequirementCommandHandler,
    RequirementQueryHandler,
)
from wasl.modules.requirements.application.ports import RequirementFilter
from wasl.modules.requirements.presentation.schemas import (
    CaptureRequirementRequest,
    RequirementLedgerResponse,
    RequirementResponse,
    UpdateRequirementRequest,
)

router = APIRouter(
    prefix="/api/v1/projects/{project_id}/requirements",
    tags=["requirements"],
)


@router.get("", response_model=list[RequirementResponse])
async def list_requirements(
    project_id: UUID,
    status_filter: str | None = Query(default=None, alias="status"),
    category: str | None = Query(default=None),
    priority: str | None = Query(default=None),
    search: str | None = Query(default=None, max_length=120),
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> list[RequirementResponse]:
    handler = RequirementQueryHandler(uow, ProjectQueryHandler(uow))
    items = await handler.list_requirements(
        project_id,
        RequirementFilter(
            status=status_filter,
            category=category,
            priority=priority,
            search=search,
        ),
    )
    return [RequirementResponse.from_domain(item) for item in items]


@router.get("/ledger", response_model=RequirementLedgerResponse)
async def get_ledger(
    project_id: UUID,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> RequirementLedgerResponse:
    projects = ProjectQueryHandler(uow)
    handler = RequirementQueryHandler(uow, projects)
    items = await handler.list_requirements(project_id)
    stats = await handler.get_stats(project_id)
    return RequirementLedgerResponse(
        items=[RequirementResponse.from_domain(item) for item in items],
        total=stats.total,
        approved=stats.approved,
        approval_percent=stats.approval_percent,
        by_status=stats.by_status,
    )


@router.post("", response_model=RequirementResponse, status_code=status.HTTP_201_CREATED)
async def capture_requirement(
    project_id: UUID,
    body: CaptureRequirementRequest,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> RequirementResponse:
    handler = RequirementCommandHandler(uow, ProjectQueryHandler(uow))
    item = await handler.capture_requirement(
        CaptureRequirementCmd(project_id=project_id, **body.model_dump())
    )
    return RequirementResponse.from_domain(item)


@router.patch("/{requirement_id}", response_model=RequirementResponse)
async def update_requirement(
    project_id: UUID,
    requirement_id: UUID,
    body: UpdateRequirementRequest,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> RequirementResponse:
    handler = RequirementCommandHandler(uow, ProjectQueryHandler(uow))
    item = await handler.update_requirement(
        UpdateRequirementCmd(
            project_id=project_id,
            requirement_id=requirement_id,
            **body.model_dump(exclude_unset=True),
        )
    )
    return RequirementResponse.from_domain(item)


@router.post("/{requirement_id}/cycle-status", response_model=RequirementResponse)
async def cycle_status(
    project_id: UUID,
    requirement_id: UUID,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> RequirementResponse:
    handler = RequirementCommandHandler(uow, ProjectQueryHandler(uow))
    item = await handler.cycle_status(
        CycleStatusCmd(project_id=project_id, requirement_id=requirement_id)
    )
    return RequirementResponse.from_domain(item)


@router.delete("/{requirement_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_requirement(
    project_id: UUID,
    requirement_id: UUID,
    uow: UnitOfWork = Depends(get_uow),
    _: Architect | None = Depends(get_optional_architect),
) -> Response:
    handler = RequirementCommandHandler(uow, ProjectQueryHandler(uow))
    await handler.delete_requirement(
        DeleteRequirementCmd(project_id=project_id, requirement_id=requirement_id)
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
