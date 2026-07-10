# Fitness App

Cross-platform fitness tracker — **Android MVP**, built with Python, KivyMD and
SQLAlchemy. iOS is planned post-MVP (requires a Mac). See
[WORKFLOW.md](WORKFLOW.md) for the full 12-week plan.

## Project layout

```
fitness_app/
├── app/
│   ├── main.py            # KivyMD app entry point
│   ├── models/            # SQLAlchemy models (UUID + timestamps + soft-delete)
│   ├── repositories/      # Data-access layer (repository pattern)
│   ├── services/          # Business logic (added in later phases)
│   ├── db/                # Engine/session, seed data
│   └── ui/                # Screens, components, .kv layouts
├── tests/                 # pytest suite (in-memory SQLite)
├── migrations/            # Alembic
├── data/                  # SQLite DB (created at runtime, git-ignored)
├── main.py                # Root entry point for Buildozer
├── buildozer.spec         # Android packaging config
├── requirements.txt       # App runtime deps
└── requirements-dev.txt   # Dev/test/CI tooling
```

## Desktop development (Windows / Mac / Linux)

Use desktop to iterate on UI and logic quickly; use a real Android device to
verify touch behaviour.

```bash
python -m venv .venv
# Windows PowerShell:  .venv\Scripts\Activate.ps1
# bash:                source .venv/bin/activate

pip install -r requirements.txt -r requirements-dev.txt

# Run the app
python -m app.main

# Run the test suite
pytest

# Lint / format
ruff check .
ruff format .

# (Optional) install the pre-commit hooks
pre-commit install
```

## Database & migrations

`app.main` calls `init_db()` (create-all) + seeds exercises so you have a
runnable DB immediately. **Alembic is the source of truth for schema changes** —
create the first migration once you're happy with the models:

```bash
alembic revision --autogenerate -m "initial schema"
alembic upgrade head
```

## Android build (from Windows → via WSL2)

Buildozer runs on Linux, so on Windows you build inside **WSL2 (Ubuntu)**.

```bash
# One-time, inside WSL2:
sudo apt update && sudo apt install -y python3-pip openjdk-17-jdk zip unzip \
    autoconf libtool pkg-config zlib1g-dev libncurses-dev libtinfo6 cmake libffi-dev libssl-dev
pip install --user buildozer cython

# From the project root (mounted under /mnt/c/... in WSL):
buildozer -v android debug        # produces bin/*.apk
```

Then install on a connected phone (USB debugging on):

```bash
buildozer android deploy run logcat
```

> **Week 1 goal:** get *any* APK onto a real device to prove the toolchain,
> before building features. The first Buildozer run downloads the Android SDK/NDK
> and is slow (30+ min); later runs are fast.

## Status

Week 1 skeleton: project structure, sync-ready models, repository + tests,
KivyMD shell (5-screen bottom nav), Alembic, CI, and Android build config.
