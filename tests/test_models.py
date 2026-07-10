"""Smoke tests for the sync-ready base model behaviour."""

from __future__ import annotations

from app.models.exercise import Exercise
from app.models.user import User
from app.models.workout import Workout
from app.models.workout_set import WorkoutSet


def test_uuid_and_timestamps_are_populated(session):
    ex = Exercise(name="Bench Press")
    session.add(ex)
    session.flush()

    assert isinstance(ex.id, str) and len(ex.id) == 36
    assert ex.created_at is not None
    assert ex.updated_at is not None
    assert ex.deleted_at is None
    assert ex.is_deleted is False


def test_relationships_and_cascade(session):
    user = User(name="Test User")
    workout = Workout(user=user, name="Push Day")
    exercise = Exercise(name="Overhead Press")
    workout.sets.append(WorkoutSet(exercise=exercise, set_number=1, reps=5, weight_kg=40.0))
    session.add_all([user, workout, exercise])
    session.flush()

    assert workout.user is user
    assert workout.sets[0].exercise is exercise
    assert user.workouts == [workout]
