from __future__ import annotations

import inspect
import logging
from collections.abc import Awaitable, Callable
from typing import Any

from wasl.shared.events.bus import DomainEvent, EventBus

EventHandler = Callable[[DomainEvent], Awaitable[None] | None]

logger = logging.getLogger("wasl.events")


class InProcessEventDispatcher(EventBus):
    """Tiny synchronous fan-out bus used by the modular monolith."""

    def __init__(self) -> None:
        self._handlers: dict[str, list[EventHandler]] = {}

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        self._handlers.setdefault(event_name, []).append(handler)

    async def publish(self, events: list[DomainEvent]) -> None:
        for domain_event in events:
            handlers = self._handlers.get(domain_event.event_name, [])
            wildcard = self._handlers.get("*", []) if domain_event.event_name != "*" else []
            for handler in [*handlers, *wildcard]:
                try:
                    result = handler(domain_event)
                    if inspect.isawaitable(result):
                        await result
                except Exception:  # noqa: BLE001 - a handler must not break the request
                    logger.exception("Event handler failed for %s", domain_event.event_name)


def _log_event(domain_event: DomainEvent) -> None:
    logger.info("domain_event=%s payload=%s", domain_event.event_name, _safe_repr(domain_event))


def _safe_repr(value: Any) -> str:
    try:
        return repr(value)
    except Exception:  # noqa: BLE001
        return "<unrepresentable>"


def build_default_dispatcher() -> InProcessEventDispatcher:
    dispatcher = InProcessEventDispatcher()
    dispatcher.subscribe("*", _log_event)
    return dispatcher


__all__ = ["EventHandler", "InProcessEventDispatcher", "build_default_dispatcher"]
