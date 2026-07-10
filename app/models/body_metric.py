"""Body metrics: weight, body-fat %, and circumference measurements.

A single flexible table (``metric_type`` + ``value``) covers weight and every
measurement without adding a column per body part. Values are canonical: kg for
weight, cm for lengths, % for body fat."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel, utcnow
from app.models.types import GUID

if TYPE_CHECKING:
    from app.models.user import User

METRIC_WEIGHT = "weight"
METRIC_BODY_FAT = "body_fat"
METRIC_WAIST = "waist"
METRIC_CHEST = "chest"
METRIC_HIPS = "hips"


class BodyMetric(BaseModel):
    __tablename__ = "body_metrics"

    user_id: Mapped[str] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    metric_type: Mapped[str] = mapped_column(String(40), index=True)
    value: Mapped[float] = mapped_column(Float)
    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, index=True
    )

    user: Mapped[User] = relationship(back_populates="body_metrics")
