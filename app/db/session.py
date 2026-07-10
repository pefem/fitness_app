"""Database engine and session factory.

On Android the SQLite file lives in the app's private storage; on desktop it
lives in ``<project>/data/fitness.db``. Alembic is the source of truth for
schema changes — ``init_db()`` (create_all) is only a dev-time convenience for
getting a runnable database before the first migration is written.
"""

from __future__ import annotations

from pathlib import Path

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

import app.models  # noqa: F401  (register models on the metadata)
from app.models.base import Base


def get_db_path() -> str:
    """Resolve a writable path for the SQLite file on the current platform."""
    try:
        from kivy.utils import platform

        if platform == "android":
            from android.storage import app_storage_path  # type: ignore

            base = Path(app_storage_path())
        else:
            base = _project_data_dir()
    except Exception:
        # Running outside Kivy (tests, Alembic, CI) — use the project data dir.
        base = _project_data_dir()

    base.mkdir(parents=True, exist_ok=True)
    return str(base / "fitness.db")


def _project_data_dir() -> Path:
    return Path(__file__).resolve().parents[2] / "data"


def get_engine(url: str | None = None) -> Engine:
    if url is None:
        url = f"sqlite:///{get_db_path()}"
    return create_engine(url, echo=False, future=True)


engine: Engine = get_engine()
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False, future=True)


def get_session() -> Session:
    return SessionLocal()


def init_db() -> None:
    """Create tables if absent. Dev convenience only — use Alembic for changes."""
    Base.metadata.create_all(engine)
