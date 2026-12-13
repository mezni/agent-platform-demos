from __future__ import annotations

import re
from dataclasses import dataclass
from enum import StrEnum

from wasl.shared.kernel.exceptions import DomainValidationError

_EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class Role(StrEnum):
    ARCHITECT = "architect"
    LEAD_ARCHITECT = "lead-architect"
    ADMIN = "admin"

    @property
    def label(self) -> str:
        return {
            Role.ARCHITECT: "Architect",
            Role.LEAD_ARCHITECT: "Lead Architect",
            Role.ADMIN: "Administrator",
        }[self]


@dataclass(frozen=True)
class Email:
    value: str

    @classmethod
    def parse(cls, value: str) -> Email:
        normalized = (value or "").strip().lower()
        if not _EMAIL_PATTERN.match(normalized):
            raise DomainValidationError("A valid email address is required.")
        return cls(normalized)

    def __str__(self) -> str:
        return self.value
