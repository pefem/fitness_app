[app]

# Application metadata
title = Fitness
package.name = fitnessapp
package.domain = com.example.fitness
version = 0.1.0

# Source
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf
# Keep the packaged app small — exclude dev-only trees.
source.exclude_dirs = tests, migrations, .git, .github, .buildozer, bin, data, __pycache__

# Requirements. Only runtime deps go here (no alembic/pytest/ruff).
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow,sqlalchemy

# Orientation & display
orientation = portrait
fullscreen = 0

# Android
android.api = 34
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
# No special permissions needed for the MVP (SQLite lives in private app storage).
android.permissions =

# iOS packaging is configured later (post-MVP) and requires macOS + Xcode.

[buildozer]
log_level = 2
warn_on_root = 1
