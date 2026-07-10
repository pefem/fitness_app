"""User goals with progress tracking and completion state."""

from __future__ import annotations

from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Date, DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel
from app.models.types import GUID

if TYPE_CHECKING:
    from app.models.user import User

GOAL_TARGET_WEIGHT = "target_weight"
GOAL_WORKOUTS_PER_WEEK = "workouts_per_week"

STATUS_ACTIVE = "active"
STATUS_COMPLETED = "completed"
STATUS_ABANDONED = "abandoned"


class Goal(BaseModel):
    __tablename__ = "goals"

    user_id: Mapped[str] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    goal_type: Mapped[str] = mapped_column(String(40))
    target_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    current_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    target_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default=STATUS_ACTIVE)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    user: Mapped[User] = relationship(back_populates="goals")
