from __future__ import annotations

from dataclasses import dataclass

from wasl.modules.identity.domain.events import ArchitectRegistered
from wasl.modules.identity.domain.value_objects import Email, Role
from wasl.shared.kernel.entity import AggregateRoot
from wasl.shared.kernel.exceptions import DomainValidationError


@dataclass
class Architect(AggregateRoot):
    email: str = ""
    name: str = ""
    role: str = Role.ARCHITECT.value
    password_hash: str = ""
    avatar_color: str = "#2563eb"

    @classmethod
    def register(
        cls,
        *,
        email: str,
        name: str,
        password_hash: str,
        role: str = Role.ARCHITECT.value,
        avatar_color: str = "#2563eb",
    ) -> Architect:
        clean_name = (name or "").strip()
        if len(clean_name) < 2:
            raise DomainValidationError("Architect name must be at least 2 characters.")
        if not password_hash:
            raise DomainValidationError("Password hash is required.")

        architect = cls(
            email=str(Email.parse(email)),
            name=clean_name,
            role=Role(role).value,
            password_hash=password_hash,
            avatar_color=avatar_color or "#2563eb",
        )
        architect.record_event(
            ArchitectRegistered(architect_id=architect.id, email=architect.email)
        )
        return architect

    @property
    def initials(self) -> str:
        parts = [part for part in self.name.split() if part]
        if not parts:
            return "WA"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return (parts[0][0] + parts[-1][0]).upper()
