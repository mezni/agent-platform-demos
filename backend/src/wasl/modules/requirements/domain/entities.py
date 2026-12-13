from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID, uuid4

from wasl.modules.requirements.domain.events import (
    RequirementApproved,
    RequirementCaptured,
    RequirementStatusChanged,
    RequirementUpdated,
)
from wasl.modules.requirements.domain.value_objects import (
    NEXT_STATUS,
    MoSCoWPriority,
    RequirementCategory,
    RequirementStatus,
)
from wasl.shared.kernel.entity import AggregateRoot, uuid7
from wasl.shared.kernel.exceptions import DomainValidationError


@dataclass(frozen=True)
class AcceptanceCriterion:
    id: str = field(default_factory=lambda: uuid4().hex[:8])
    text: str = ""


@dataclass
class RequirementItem(AggregateRoot):
    project_id: UUID = field(default_factory=uuid7)
    code: str = ""
    title: str = ""
    category: str = RequirementCategory.FUNCTIONAL.value
    priority: str = MoSCoWPriority.MUST.value
    status: str = RequirementStatus.DRAFT.value
    story: str = ""
    acceptance_criteria: list[AcceptanceCriterion] = field(default_factory=list)
    position: int = 0

    @classmethod
    def capture(
        cls,
        *,
        project_id: UUID,
        code: str,
        title: str,
        category: str,
        priority: str,
        story: str = "",
        acceptance_criteria: list[str] | None = None,
        position: int = 0,
    ) -> RequirementItem:
        clean_title = (title or "").strip()
        if len(clean_title) < 3:
            raise DomainValidationError("Requirement title must be at least 3 characters.")
        if len(clean_title) > 240:
            raise DomainValidationError("Requirement title cannot exceed 240 characters.")
        if not (code or "").strip():
            raise DomainValidationError("Requirement code is required.")

        item = cls(
            project_id=project_id,
            code=code.strip().upper(),
            title=clean_title,
            category=RequirementCategory.parse(category).value,
            priority=MoSCoWPriority.parse(priority).value,
            status=RequirementStatus.DRAFT.value,
            story=(story or "").strip(),
            acceptance_criteria=cls._criteria_from_text(acceptance_criteria),
            position=position,
        )
        item.record_event(
            RequirementCaptured(
                requirement_id=item.id,
                project_id=item.project_id,
                code=item.code,
                title=item.title,
            )
        )
        return item

    def update(
        self,
        *,
        title: str | None = None,
        category: str | None = None,
        priority: str | None = None,
        story: str | None = None,
        acceptance_criteria: list[str] | None = None,
    ) -> None:
        changed = False

        if title is not None and title.strip() != self.title:
            clean_title = title.strip()
            if len(clean_title) < 3:
                raise DomainValidationError("Requirement title must be at least 3 characters.")
            self.title = clean_title
            changed = True
        if category is not None:
            parsed_category = RequirementCategory.parse(category).value
            if parsed_category != self.category:
                self.category = parsed_category
                changed = True
        if priority is not None:
            parsed_priority = MoSCoWPriority.parse(priority).value
            if parsed_priority != self.priority:
                self.priority = parsed_priority
                changed = True
        if story is not None and story.strip() != self.story:
            self.story = story.strip()
            changed = True
        if acceptance_criteria is not None:
            new_criteria = self._criteria_from_text(acceptance_criteria)
            if [criterion.text for criterion in new_criteria] != [
                criterion.text for criterion in self.acceptance_criteria
            ]:
                self.acceptance_criteria = new_criteria
                changed = True

        if not changed:
            return

        approval_reset = self.status_enum is RequirementStatus.APPROVED
        if approval_reset:
            self.status = RequirementStatus.DRAFT.value
        self.record_event(
            RequirementUpdated(requirement_id=self.id, approval_reset=approval_reset)
        )

    def cycle_status(self) -> RequirementStatus:
        previous = self.status_enum
        next_status = NEXT_STATUS[previous]
        self.status = next_status.value
        self.record_event(
            RequirementStatusChanged(
                requirement_id=self.id,
                from_status=previous.value,
                to_status=next_status.value,
            )
        )
        if next_status is RequirementStatus.APPROVED:
            self.record_event(RequirementApproved(requirement_id=self.id, code=self.code))
        return next_status

    def approve(self) -> None:
        if self.status_enum is RequirementStatus.APPROVED:
            return
        previous = self.status
        self.status = RequirementStatus.APPROVED.value
        self.record_event(
            RequirementStatusChanged(
                requirement_id=self.id,
                from_status=previous,
                to_status=RequirementStatus.APPROVED.value,
            )
        )
        self.record_event(RequirementApproved(requirement_id=self.id, code=self.code))

    @property
    def status_enum(self) -> RequirementStatus:
        return RequirementStatus.parse(self.status)

    @property
    def priority_enum(self) -> MoSCoWPriority:
        return MoSCoWPriority.parse(self.priority)

    @property
    def category_enum(self) -> RequirementCategory:
        return RequirementCategory.parse(self.category)

    @property
    def is_approved(self) -> bool:
        return self.status_enum is RequirementStatus.APPROVED

    @staticmethod
    def _criteria_from_text(values: list[str] | None) -> list[AcceptanceCriterion]:
        return [
            AcceptanceCriterion(text=value.strip())
            for value in (values or [])
            if value and value.strip()
        ]
