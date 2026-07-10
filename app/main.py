"""KivyMD application entry point.

Run from the project root with ``python -m app.main`` (desktop dev), or via the
root-level ``main.py`` that Buildozer packages for Android.
"""

from __future__ import annotations

from pathlib import Path

from kivy.lang import Builder
from kivymd.app import MDApp

from app.db.seed import seed_exercises
from app.db.session import get_session, init_db

_KV_FILE = Path(__file__).parent / "ui" / "kv" / "main.kv"


class FitnessApp(MDApp):
    def build(self):
        self.title = "Fitness"
        self.theme_cls.primary_palette = "Teal"
        self.theme_cls.theme_style = "Light"

        # Dev bootstrap: ensure a database exists and the catalogue is seeded.
        # (Alembic takes over as the schema source of truth once migrations land.)
        init_db()
        with get_session() as session:
            seed_exercises(session)

        return Builder.load_file(str(_KV_FILE))


def main() -> None:
    FitnessApp().run()


if __name__ == "__main__":
    main()
