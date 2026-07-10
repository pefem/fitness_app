# CLAUDE.md

Project context for Claude Code. Read this first when working in this repo.

## What this is

A cross-platform fitness tracking app. **Android is the MVP target**; iOS is
post-MVP (it needs a Mac, which the developer does not currently have — they work
on Windows 11). One Python codebase serves both platforms.

- **Full plan:** [WORKFLOW.md](WORKFLOW.md) — 12-week phased roadmap (start 22 Jun 2026, MVP 13 Sep 2026).
- **Setup / run instructions:** [README.md](README.md).
- **Current status:** Week 1 skeleton complete and verified (models, repositories, tests, Alembic, CI, Android build config). Features not yet built.

## Stack

| Layer | Choice | Notes |
|---|---|---|
| UI | **KivyMD 1.2.0** (on Kivy 2.3.0) | Pinned. KivyMD 2.x has a different API — do not upgrade casually. |
| ORM | **SQLAlchemy 2.0** (`<2.1`) | Modern `Mapped[...]` / `mapped_column` style. |
| Migrations | **Alembic** | Source of truth for schema. |
| DB | **SQLite** (MVP) → **PostgreSQL** (Phase 12) | The `GUID` type already renders correctly on both. |
| Android packaging | **Buildozer** (run in WSL2) | Buildozer does not run natively on Windows. |
| Lint/format | **ruff** | Test with **pytest**. |

## Commands

Run from the project root inside the virtualenv (`.venv`).

```bash
python -m app.main                 # run the app (desktop dev; needs kivy+kivymd)
pytest                             # run tests (data layer only — no GUI needed)
ruff check .                       # lint
ruff format .                      # format

alembic revision --autogenerate -m "msg"   # create a migration after model changes
alembic upgrade head                        # apply migrations
python -m app.db.seed                       # (re)seed the exercise catalogue (idempotent)
```

Two requirements files: `requirements.txt` (app runtime: kivy/kivymd/sqlalchemy)
and `requirements-dev.txt` (sqlalchemy/alembic/pytest/ruff — **no GUI**, so CI and
tests stay fast). CI (`.github/workflows/ci.yml`) installs only the dev set.

## Architecture

Layered, dependencies point downward. **UI never touches the DB directly** — it
goes through repositories.

```
ui/ (KivyMD screens, .kv)  →  services/ (business logic)  →  repositories/ (data access)  →  models/ (SQLAlchemy)
                                                                                              db/ (engine, session, seed)
```

- **`app/models/`** — one model per file; all re-exported from `app/models/__init__.py`.
  Import that package before creating tables / running Alembic so `relationship()`
  string refs resolve against the shared registry.
- **`app/repositories/`** — `BaseRepository` provides `add`/`get`/`list`/`soft_delete`.
  `ExerciseRepository` is the template; add one per entity in Week 2.
- **`app/db/session.py`** — `get_engine`, `SessionLocal`, `get_session`, `init_db`.
  Resolves the SQLite path per platform (Android private storage vs `data/`).

## Non-obvious conventions — follow these

1. **Every table inherits `BaseModel`** (`app/models/base.py`): UUID `id`,
   `created_at`, `updated_at`, `deleted_at`. This is deliberate — the timestamps +
   soft-delete are the foundation of the **Phase 13 offline-sync engine**. Do not
   add a table with a plain autoincrement int PK or a hard delete.
2. **Never hard-delete.** Use `repository.soft_delete()`; reads already filter out
   rows where `deleted_at IS NOT NULL`.
3. **Store canonical units** — kg for weight, cm for lengths, % for body fat.
   Convert to imperial only at the UI layer (`User.unit_system`).
4. **UUID PKs use the custom `GUID` type** (`app/models/types.py`), not
   `Integer`. It maps to native UUID on Postgres and CHAR(36) on SQLite.
5. **Repositories `flush`, callers `commit`** — so a multi-step operation is one
   transaction. Don't scatter `commit()` inside repository methods.
6. **After changing a model, generate a migration** (`alembic revision --autogenerate`).
   `init_db()` (create_all) is a dev convenience only, not the schema source of truth.
7. **Enum-like fields are plain strings** with module-level constants (e.g.
   `CATEGORY_STRENGTH`, `STATUS_ACTIVE`), not DB enums — keeps migrations simple.
8. **`migrations/versions/` is generated code** and is excluded from ruff. If a
   migration references the `GUID` type, the `render_item` hook in
   `migrations/env.py` adds the import automatically.

## Gotchas

- **Buildozer/Android:** the entry point Buildozer packages is the **root** `main.py`,
  which delegates to `app.main`. Keep both in sync.
- **KivyMD version:** the `.kv` in `app/ui/kv/main.kv` uses the KivyMD 1.2.0 API
  (`MDBottomNavigation`, `MDTopAppBar`). A 2.x upgrade would break it.
- **Tests use in-memory SQLite** (`conftest.py`) — they never touch `data/fitness.db`.

## Verify before claiming done

Run `ruff check . && pytest`. For schema changes, also run
`alembic upgrade head` against a scratch DB. The Kivy GUI can't be launched
headlessly here, so verify UI changes on a real desktop/device run.
