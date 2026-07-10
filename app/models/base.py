"""Declarative base and the shared columns every table carries.

Every model inherits ``id`` (UUID), ``created_at``, ``updated_at`` and
``deleted_at``. The timestamps + soft-delete pattern is the foundation of the
Phase 13 sync engine (conflict resolution needs to know when a row changed, and
deletes must be tombstones, not hard removals).
"""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from app.models.types import GUID, new_uuid


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class Base(DeclarativeBase):
    """Root declarative base — shares one registry across all models."""


class BaseModel(Base):
    """Abstract base carrying identity, audit timestamps and soft-delete."""

    __abstract__ = True

    id: Mapped[str] = mapped_column(GUID, primary_key=True, default=new_uuid)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utcnow,
        onupdate=utcnow,
        server_default=func.now(),
    )
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), default=None, nullable=True
    )

    @property
    def is_deleted(self) -> bool:
        return self.deleted_at is not None

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"<{type(self).__name__} id={self.id}>"
