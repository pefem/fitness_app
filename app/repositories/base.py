"""Generic repository — the data-access seam every feature builds on.

Reads exclude soft-deleted rows; ``soft_delete`` sets ``deleted_at`` instead of
issuing a DELETE, preserving the tombstone the sync engine will need later.
Repositories ``flush`` (assign PKs, run constraints) but leave ``commit`` to the
caller so a whole workflow can be one transaction.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.base import BaseModel, utcnow

T = TypeVar("T", bound=BaseModel)


class BaseRepository(Generic[T]):
    model: type[T]

    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, obj: T) -> T:
        self.session.add(obj)
        self.session.flush()
        return obj

    def get(self, id_: str) -> T | None:
        obj = self.session.get(self.model, id_)
        if obj is None or obj.deleted_at is not None:
            return None
        return obj

    def list(self) -> Sequence[T]:
        stmt = select(self.model).where(self.model.deleted_at.is_(None))
        return self.session.scalars(stmt).all()

    def soft_delete(self, obj: T) -> None:
        obj.deleted_at = utcnow()
        self.session.flush()
