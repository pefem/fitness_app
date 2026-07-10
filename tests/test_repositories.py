"""Tests for the repository layer, including soft-delete semantics."""

from __future__ import annotations

from app.db.seed import seed_exercises
from app.models.exercise import Exercise
from app.repositories.exercise_repository import ExerciseRepository


def test_add_and_get(session):
    repo = ExerciseRepository(session)
    ex = repo.add(Exercise(name="Bench Press", category="strength", muscle_group="chest"))

    fetched = repo.get(ex.id)
    assert fetched is not None
    assert fetched.name == "Bench Press"


def test_soft_delete_hides_row(session):
    repo = ExerciseRepository(session)
    ex = repo.add(Exercise(name="Squat"))

    repo.soft_delete(ex)

    assert ex.deleted_at is not None
    assert repo.get(ex.id) is None
    assert list(repo.list()) == []


def test_search_is_case_insensitive(session):
    repo = ExerciseRepository(session)
    repo.add(Exercise(name="Barbell Row"))
    repo.add(Exercise(name="Bench Press"))

    results = repo.search("bench")
    assert len(results) == 1
    assert results[0].name == "Bench Press"


def test_seed_is_idempotent(session):
    first = seed_exercises(session)
    second = seed_exercises(session)

    assert first > 0
    assert second == 0
