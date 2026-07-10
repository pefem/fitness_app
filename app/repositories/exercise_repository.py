"""Exercise data access — the template for the other repositories (Week 2)."""

from __future__ import annotations

from collections.abc import Sequence

from sqlalchemy import select

from app.models.exercise import Exercise
from app.repositories.base import BaseRepository


class ExerciseRepository(BaseRepository[Exercise]):
    model = Exercise

    def search(self, query: str) -> Sequence[Exercise]:
        """Case-insensitive name search, excluding soft-deleted rows."""
        stmt = select(Exercise).where(
            Exercise.deleted_at.is_(None),
            Exercise.name.ilike(f"%{query}%"),
        )
        return self.session.scalars(stmt).all()

    def by_category(self, category: str) -> Sequence[Exercise]:
        stmt = select(Exercise).where(
            Exercise.deleted_at.is_(None),
            Exercise.category == category,
        )
        return self.session.scalars(stmt).all()
