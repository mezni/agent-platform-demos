from __future__ import annotations

import secrets
import time
from dataclasses import dataclass, field
from uuid import UUID

from wasl.shared.events.bus import DomainEvent


def uuid7() -> UUID:
    """Time-ordered UUID (RFC 9562) without external dependencies."""
    timestamp_ms = int(time.time() * 1000) & ((1 << 48) - 1)
    rand_a = secrets.randbits(12)
    rand_b = secrets.randbits(62)
    value = (timestamp_ms << 80) | (0x7 << 76) | (rand_a << 64) | (0b10 << 62) | rand_b
    return UUID(int=value)


@dataclass
class AggregateRoot:
    id: UUID = field(default_factory=uuid7)
    _events: list[DomainEvent] = field(default_factory=list, init=False, repr=False)

    @property
    def domain_events(self) -> list[DomainEvent]:
        return list(self._events)

    def record_event(self, event: DomainEvent) -> None:
        self._events.append(event)

    def pull_events(self) -> list[DomainEvent]:
        events = list(self._events)
        self._events.clear()
        return events


BaseEntity = AggregateRoot
