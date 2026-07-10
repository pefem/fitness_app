"""Shared pytest fixtures.

Each test gets a fresh in-memory SQLite database — fast, isolated, and it never
touches the real ``data/fitness.db``.
"""

from __future__ import annotations

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

import app.models  # noqa: F401  (register models on the metadata)
from app.models.base import Base


@pytest.fixture
def session() -> Session:
    engine = create_engine("sqlite:///:memory:", future=True)
    Base.metadata.create_all(engine)
    testing_session = sessionmaker(bind=engine, expire_on_commit=False, future=True)
    with testing_session() as s:
        yield s
