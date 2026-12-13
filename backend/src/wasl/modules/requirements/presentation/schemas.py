from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel, Field

from wasl.modules.requirements.domain.entities import RequirementItem


class CaptureRequirementRequest(BaseModel):
    title: str = Field(min_length=3, max_length=240)
    category: str = "Functional"
    priority: str = "Must"
    story: str = Field(default="", max_length=4000)
    acceptance_criteria: list[str] = Field(default_factory=list)
    code: str = Field(default="", max_length=32)


class UpdateRequirementRequest(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=240)
    category: str | None = None
    priority: str | None = None
    story: str | None = Field(default=None, max_length=4000)
    acceptance_criteria: list[str] | None = None


class RequirementResponse(BaseModel):
    id: UUID
    project_id: UUID
    code: str
    title: str
    category: str
    priority: str
    status: str
    story: str
    acceptance_criteria: list[str]
    position: int
    is_approved: bool

    @classmethod
    def from_domain(cls, item: RequirementItem) -> RequirementResponse:
        return cls(
            id=item.id,
            project_id=item.project_id,
            code=item.code,
            title=item.title,
            category=item.category,
            priority=item.priority,
            status=item.status,
            story=item.story,
            acceptance_criteria=[criterion.text for criterion in item.acceptance_criteria],
            position=item.position,
            is_approved=item.is_approved,
        )


class RequirementLedgerResponse(BaseModel):
    items: list[RequirementResponse]
    total: int
    approved: int
    approval_percent: int
    by_status: dict[str, int]
