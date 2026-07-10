"""Exercise catalogue. Seeded with common exercises; users can add custom ones."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.workout_set import WorkoutSet

# Suggested vocabularies (kept as plain strings for easy cross-DB migration).
CATEGORY_STRENGTH = "strength"
CATEGORY_CARDIO = "cardio"
CATEGORY_MOBILITY = "mobility"


class Exercise(BaseModel):
    __tablename__ = "exercises"

    name: Mapped[str] = mapped_column(String(120), index=True)
    category: Mapped[str | None] = mapped_column(String(60), nullable=True)
    muscle_group: Mapped[str | None] = mapped_column(String(60), nullable=True)
    equipment: Mapped[str | None] = mapped_column(String(60), nullable=True)
    instructions: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_custom: Mapped[bool] = mapped_column(Boolean, default=False)

    sets: Mapped[list[WorkoutSet]] = relationship(back_populates="exercise")
