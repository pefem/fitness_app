"""User model. Single-user in the MVP, but every record is scoped to a user so
multi-device / multi-account support (post-MVP) needs no schema change."""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel

if TYPE_CHECKING:
    from app.models.body_metric import BodyMetric
    from app.models.goal import Goal
    from app.models.workout import Workout

# Canonical storage is metric (kg / cm); `unit_system` only affects display.
UNIT_METRIC = "metric"
UNIT_IMPERIAL = "imperial"


class User(BaseModel):
    __tablename__ = "users"

    name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    unit_system: Mapped[str] = mapped_column(String(10), default=UNIT_METRIC)

    workouts: Mapped[list[Workout]] = relationship(back_populates="user")
    body_metrics: Mapped[list[BodyMetric]] = relationship(back_populates="user")
    goals: Mapped[list[Goal]] = relationship(back_populates="user")
