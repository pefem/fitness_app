"""A single set within a workout: which exercise, and the numbers recorded.

Cardio-style fields (duration/distance) and strength-style fields (reps/weight)
are all nullable so one table serves every exercise type. Weights are stored in
kg (canonical); the UI converts for imperial users."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Float, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.types import GUID

if TYPE_CHECKING:
    from app.models.exercise import Exercise
    from app.models.workout import Workout


class WorkoutSet(BaseModel):
    __tablename__ = "workout_sets"

    workout_id: Mapped[str] = mapped_column(GUID, ForeignKey("workouts.id"), index=True)
    exercise_id: Mapped[str] = mapped_column(GUID, ForeignKey("exercises.id"), index=True)
    set_number: Mapped[int] = mapped_column(Integer, default=1)
    reps: Mapped[int | None] = mapped_column(Integer, nullable=True)
    weight_kg: Mapped[float | None] = mapped_column(Float, nullable=True)
    duration_seconds: Mapped[int | None] = mapped_column(Integer, nullable=True)
    distance_m: Mapped[float | None] = mapped_column(Float, nullable=True)

    workout: Mapped[Workout] = relationship(back_populates="sets")
    exercise: Mapped[Exercise] = relationship(back_populates="sets")
