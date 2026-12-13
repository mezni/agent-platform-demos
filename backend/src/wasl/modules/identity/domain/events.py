from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID

from wasl.shared.events.bus import DomainEvent


@dataclass(frozen=True)
class ArchitectRegistered(DomainEvent):
    architect_id: UUID | None = field(default=None)
    email: str = ""
