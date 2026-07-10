"""A workout session belonging to a user, containing many sets."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel, utcnow
from app.models.types import GUID

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.workout_set import WorkoutSet


class Workout(BaseModel):
    __tablename__ = "workouts"

    user_id: Mapped[str] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    performed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, index=True
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    user: Mapped[User] = relationship(back_populates="workouts")
    sets: Mapped[list[WorkoutSet]] = relationship(
        back_populates="workout", cascade="all, delete-orphan"
    )
