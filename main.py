"""Root entry point.

Buildozer looks for ``main.py`` at the project root; this simply delegates to the
real app package so the Android build and desktop dev share one code path.
"""

from app.main import main

if __name__ == "__main__":
    main()
