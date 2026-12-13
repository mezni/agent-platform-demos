from __future__ import annotations

from enum import Enum

from wasl.shared.kernel.exceptions import DomainValidationError


class MoSCoWPriority(str, Enum):
    MUST = "Must"
    SHOULD = "Should"
    COULD = "Could"
    WONT = "Wont"

    @classmethod
    def parse(cls, value: str) -> MoSCoWPriority:
        normalized = (value or "").strip().lower().replace("'", "")
        aliases = {"must": cls.MUST, "should": cls.SHOULD, "could": cls.COULD, "wont": cls.WONT,
                   "won't": cls.WONT}
        if normalized in aliases:
            return aliases[normalized]
        raise DomainValidationError(
            f"Unknown MoSCoW priority '{value}'. Expected Must, Should, Could or Wont."
        )


class RequirementStatus(str, Enum):
    DRAFT = "Draft"
    REVIEWED = "Reviewed"
    APPROVED = "Approved"

    @classmethod
    def parse(cls, value: str) -> RequirementStatus:
        normalized = (value or "").strip().lower()
        for status in cls:
            if status.value.lower() == normalized:
                return status
        raise DomainValidationError(
            f"Unknown requirement status '{value}'. Expected Draft, Reviewed or Approved."
        )


NEXT_STATUS: dict[RequirementStatus, RequirementStatus] = {
    RequirementStatus.DRAFT: RequirementStatus.REVIEWED,
    RequirementStatus.REVIEWED: RequirementStatus.APPROVED,
    RequirementStatus.APPROVED: RequirementStatus.DRAFT,
}


class RequirementCategory(str, Enum):
    FUNCTIONAL = "Functional"
    NON_FUNCTIONAL = "Non-Functional"
    SECURITY = "Security"
    DATA_AI = "Data & AI"
    INTEGRATION = "Integration"

    @property
    def code_prefix(self) -> str:
        return {
            RequirementCategory.FUNCTIONAL: "FR",
            RequirementCategory.NON_FUNCTIONAL: "NFR",
            RequirementCategory.SECURITY: "SEC",
            RequirementCategory.DATA_AI: "DAI",
            RequirementCategory.INTEGRATION: "INT",
        }[self]

    @classmethod
    def parse(cls, value: str) -> RequirementCategory:
        normalized = (value or "").strip().lower().replace("_", "-").replace(" ", "-")
        aliases = {
            "functional": cls.FUNCTIONAL,
            "fr": cls.FUNCTIONAL,
            "non-functional": cls.NON_FUNCTIONAL,
            "nfr": cls.NON_FUNCTIONAL,
            "nonfunctional": cls.NON_FUNCTIONAL,
            "security": cls.SECURITY,
            "sec": cls.SECURITY,
            "data-ai": cls.DATA_AI,
            "data-&-ai": cls.DATA_AI,
            "data": cls.DATA_AI,
            "ai": cls.DATA_AI,
            "integration": cls.INTEGRATION,
            "int": cls.INTEGRATION,
        }
        if normalized in aliases:
            return aliases[normalized]
        raise DomainValidationError(
            f"Unknown requirement category '{value}'. Expected one of: "
            f"{', '.join(category.value for category in cls)}."
        )
