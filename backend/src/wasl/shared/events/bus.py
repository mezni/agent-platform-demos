from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(frozen=True)
class DomainEvent:
    """Base class for everything recorded on an aggregate root."""

    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    @property
    def event_name(self) -> str:
        return type(self).__name__


class EventBus:
    """Minimal protocol every in-process or broker-backed bus implements."""

    async def publish(self, events: list[DomainEvent]) -> None:  # pragma: no cover - protocol
        raise NotImplementedError
