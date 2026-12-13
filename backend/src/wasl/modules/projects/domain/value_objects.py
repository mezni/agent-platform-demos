from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from enum import StrEnum

from wasl.shared.kernel.exceptions import DomainValidationError


class Archetype(StrEnum):
    GREENFIELD = "greenfield"
    MODERNIZATION = "modernization"
    INTEGRATION = "integration"
    DATA_PLATFORM = "data-platform"
    AI_ENABLEMENT = "ai-enablement"

    @property
    def label(self) -> str:
        return {
            Archetype.GREENFIELD: "Greenfield",
            Archetype.MODERNIZATION: "Modernization",
            Archetype.INTEGRATION: "Integration",
            Archetype.DATA_PLATFORM: "Data Platform",
            Archetype.AI_ENABLEMENT: "AI Enablement",
        }[self]

    @classmethod
    def parse(cls, value: str) -> Archetype:
        normalized = (value or "").strip().lower().replace("_", "-").replace(" ", "-")
        aliases = {
            "data-platform": cls.DATA_PLATFORM,
            "data": cls.DATA_PLATFORM,
            "ai": cls.AI_ENABLEMENT,
            "ai-enablement": cls.AI_ENABLEMENT,
        }
        if normalized in aliases:
            return aliases[normalized]
        try:
            return cls(normalized)
        except ValueError as exc:
            raise DomainValidationError(
                f"Unknown project archetype '{value}'. "
                f"Expected one of: {', '.join(a.value for a in cls)}."
            ) from exc


_SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


@dataclass(frozen=True)
class ProjectSlug:
    value: str

    @classmethod
    def from_name(cls, name: str) -> ProjectSlug:
        ascii_name = (
            unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode("ascii")
        )
        slug = re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")
        slug = re.sub(r"-{2,}", "-", slug)
        if not slug:
            raise DomainValidationError("Project name must contain letters or digits.")
        return cls(slug[:64].strip("-"))

    @classmethod
    def parse(cls, value: str) -> ProjectSlug:
        candidate = re.sub(r"[^a-z0-9]+", "-", (value or "").strip().lower()).strip("-")
        if not _SLUG_PATTERN.match(candidate):
            raise DomainValidationError(
                "Project code must be a lowercase slug (letters, digits and hyphens), "
                "e.g. 'clinverify'."
            )
        if not 2 <= len(candidate) <= 64:
            raise DomainValidationError("Project code must be between 2 and 64 characters.")
        return cls(candidate)

    def __str__(self) -> str:
        return self.value


@dataclass(frozen=True)
class ContextCompleteness:
    score: int

    @classmethod
    def evaluate(
        cls,
        *,
        problem_statement: str,
        stakeholders: str,
        in_scope: str,
        out_of_scope: str,
        risks: str,
        kpis: int,
    ) -> ContextCompleteness:
        checks = [
            bool(problem_statement.strip()),
            bool(stakeholders.strip()),
            bool(in_scope.strip()),
            bool(out_of_scope.strip()),
            bool(risks.strip()),
            kpis > 0,
        ]
        return cls(round((sum(checks) / len(checks)) * 100))

    @property
    def is_complete(self) -> bool:
        return self.score == 100
