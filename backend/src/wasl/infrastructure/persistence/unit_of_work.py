from __future__ import annotations

from collections.abc import AsyncIterator
from types import TracebackType

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from wasl.infrastructure.external_services.event_dispatcher import InProcessEventDispatcher
from wasl.modules.identity.infrastructure.repository import PostgresArchitectRepository
from wasl.modules.projects.infrastructure.repository import PostgresProjectRepository
from wasl.modules.requirements.infrastructure.repository import (
    PostgresRequirementRepository,
)
from wasl.shared.kernel.entity import AggregateRoot


class UnitOfWork:
    """One transaction (and one event buffer) per request.

    Repositories are exposed as module-scoped attributes so command handlers never
    reach for a global session.
    """

    def __init__(
        self,
        session_factory: async_sessionmaker[AsyncSession],
        dispatcher: InProcessEventDispatcher,
    ) -> None:
        self._session_factory = session_factory
        self._dispatcher = dispatcher
        self._pending_events: list = []
        self._committed = False
        self.session: AsyncSession | None = None
        self.projects: PostgresProjectRepository
        self.requirements: PostgresRequirementRepository
        self.architects: PostgresArchitectRepository

    async def __aenter__(self) -> UnitOfWork:
        self.session = self._session_factory()
        self.projects = PostgresProjectRepository(self.session)
        self.requirements = PostgresRequirementRepository(self.session)
        self.architects = PostgresArchitectRepository(self.session)
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        if self.session is not None:
            if not self._committed:
                await self.session.rollback()
            await self.session.close()

    def track(self, *aggregates: AggregateRoot) -> None:
        for aggregate in aggregates:
            self._pending_events.extend(aggregate.pull_events())

    async def commit(self) -> None:
        assert self.session is not None
        try:
            await self.session.commit()
        except Exception:
            await self.session.rollback()
            raise
        self._committed = True
        events, self._pending_events = self._pending_events, []
        if events:
            await self._dispatcher.publish(events)

    async def flush(self) -> None:
        assert self.session is not None
        await self.session.flush()


async def get_uow(request: Request) -> AsyncIterator[UnitOfWork]:
    async with UnitOfWork(
        request.app.state.session_factory,
        request.app.state.event_dispatcher,
    ) as uow:
        yield uow
