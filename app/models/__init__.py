"""Import every model so they register on the shared metadata.

Import this package (``import app.models``) before creating tables, running
Alembic autogenerate, or configuring mappers, so relationship() string
references resolve.
"""

from app.models.base import Base, BaseModel
from app.models.body_metric import BodyMetric
from app.models.exercise import Exercise
from app.models.goal import Goal
from app.models.user import User
from app.models.workout import Workout
from app.models.workout_set import WorkoutSet

__all__ = [
    "Base",
    "BaseModel",
    "BodyMetric",
    "Exercise",
    "Goal",
    "User",
    "Workout",
    "WorkoutSet",
]
