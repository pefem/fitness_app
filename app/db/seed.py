"""Seed data for the exercise catalogue (Week 2 deliverable).

Idempotent: running it twice will not create duplicates.
"""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.exercise import (
    CATEGORY_CARDIO,
    CATEGORY_MOBILITY,
    CATEGORY_STRENGTH,
    Exercise,
)
from app.repositories.exercise_repository import ExerciseRepository

SEED_EXERCISES: list[dict] = [
    {
        "name": "Barbell Bench Press",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "chest",
        "equipment": "barbell",
    },
    {
        "name": "Back Squat",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "legs",
        "equipment": "barbell",
    },
    {
        "name": "Deadlift",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "back",
        "equipment": "barbell",
    },
    {
        "name": "Overhead Press",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "shoulders",
        "equipment": "barbell",
    },
    {
        "name": "Barbell Row",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "back",
        "equipment": "barbell",
    },
    {
        "name": "Pull Up",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "back",
        "equipment": "bodyweight",
    },
    {
        "name": "Push Up",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "chest",
        "equipment": "bodyweight",
    },
    {
        "name": "Dumbbell Curl",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "arms",
        "equipment": "dumbbell",
    },
    {
        "name": "Tricep Pushdown",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "arms",
        "equipment": "cable",
    },
    {
        "name": "Leg Press",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "legs",
        "equipment": "machine",
    },
    {
        "name": "Plank",
        "category": CATEGORY_STRENGTH,
        "muscle_group": "core",
        "equipment": "bodyweight",
    },
    {
        "name": "Running",
        "category": CATEGORY_CARDIO,
        "muscle_group": "full body",
        "equipment": "none",
    },
    {"name": "Cycling", "category": CATEGORY_CARDIO, "muscle_group": "legs", "equipment": "bike"},
    {
        "name": "Rowing",
        "category": CATEGORY_CARDIO,
        "muscle_group": "full body",
        "equipment": "rower",
    },
    {
        "name": "Jump Rope",
        "category": CATEGORY_CARDIO,
        "muscle_group": "full body",
        "equipment": "rope",
    },
    {
        "name": "Hamstring Stretch",
        "category": CATEGORY_MOBILITY,
        "muscle_group": "legs",
        "equipment": "none",
    },
]


def seed_exercises(session: Session) -> int:
    """Insert any missing seed exercises. Returns the number added."""
    repo = ExerciseRepository(session)
    existing = {e.name for e in repo.list()}
    added = 0
    for data in SEED_EXERCISES:
        if data["name"] not in existing:
            repo.add(Exercise(**data))
            added += 1
    session.commit()
    return added


if __name__ == "__main__":
    from app.db.session import get_session, init_db

    init_db()
    with get_session() as s:
        count = seed_exercises(s)
        print(f"Seeded {count} new exercise(s).")
