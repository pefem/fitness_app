# Fitness App — Development Workflow

> **Stack:** Python · KivyMD (Kivy) · SQLAlchemy · SQLite → PostgreSQL · Alembic
> **Timeline:** 22 Jun 2026 → 13 Sep 2026 (12 weeks, single developer)
> **Target for MVP:** **Android** (mobile, touch-first). **iOS is post-MVP** — it requires a Mac, which isn't available yet.
> **Dev machine:** Windows 11 → Android builds run inside **WSL2** via Buildozer.

## Platform reality check (read once)

- **iOS cannot be built from Windows — by any framework.** Apple's toolchain (Xcode) is macOS-only. iOS is deferred until Mac access exists (owned, borrowed, or a cloud-Mac service).
- **The Python codebase is cross-platform**, so adding iOS later is a build/packaging exercise, not a rewrite. The schema and repository layers are already platform-agnostic.
- **Store accounts when you publish:** Google Play **$25 one-time** (needed for Android). Apple Developer Program **$99/year** (needed later for iOS — even for TestFlight).

---

## 0. Key decisions to lock before Week 1

These are the choices that are cheap to make now and expensive to change later. Decide them, write the answer down, and don't revisit.

| Decision | Recommendation | Why it matters |
|---|---|---|
| **Target platform (MVP)** | **Android first**, iOS post-MVP (needs a Mac) | Drives packaging, UI (touch-first), and testing. Ship one platform well, add iOS once Mac access exists. |
| **Build environment** | **WSL2 (Ubuntu) + Buildozer** on your Windows box | Buildozer doesn't run natively on Windows. Set WSL2 up in Week 1 so packaging isn't a Week-12 surprise. |
| **UI toolkit** | **KivyMD** on top of Kivy, **touch-first** | Material components (cards, lists, dialogs) that look right on Android and save days over raw Kivy. Design for finger taps, not mouse. |
| **Primary keys** | **UUIDs**, not autoincrement ints | Autoincrement IDs collide across devices. UUIDs make the Phase 13 sync engine possible without a rewrite. |
| **Every table gets** | `id (uuid)`, `created_at`, `updated_at`, `deleted_at` (soft delete) | Timestamps + soft-delete are the foundation of offline sync and conflict resolution. Add now at ~zero cost. |
| **Migrations** | **Alembic from Day 1** | Makes schema changes safe and the Postgres migration (Phase 12) routine instead of a rewrite. |
| **Units** | Store canonical (kg, cm); convert at the UI | Deciding metric/imperial later means touching every metric. Store one way, display either. |
| **Charts** | `kivy-garden.graph` or embed Matplotlib | Pick one in Week 8; don't hand-roll charts. |

---

## Guiding principles (apply every week)

1. **Test as you build.** Every feature ships with its tests in the *same* week. Weeks 11–12 are for *hardening*, not first-time testing.
2. **Vertical slices.** Prefer "one feature working end-to-end (DB → UI)" over "all models, then all UI." You learn integration problems early.
3. **Commit small and often.** Meaningful commits; a green `main` branch at the end of every week.
4. **Definition of Done** (per feature): code + tests pass + manual smoke test + committed + no known crash.

---

## Phase 1 — Setup & Architecture · Week 1 (22–28 Jun)

**Objectives**
- Finalize requirements and write user stories (as `As a user, I want… so that…`).
- Set up Git repo, Python venv, `requirements.txt` / `pyproject.toml`.
- Install: Kivy, **KivyMD**, SQLAlchemy, **Alembic**, pytest.
- Create folder structure (see below).
- Design initial schema — **with UUID PKs + timestamps + soft-delete**.
- **Add tooling now:** `ruff` (lint+format), `pytest`, a pre-commit hook, and a minimal GitHub Actions CI that runs lint + tests.
- **Set up the Android build path now, don't defer it:** install **WSL2 (Ubuntu)**, install **Buildozer** inside it, and produce one throwaway "hello world" APK on a real phone or emulator. Proving the toolchain in Week 1 removes the biggest Week-12 risk.
- Enable **USB debugging** on a physical Android device for fast on-device testing.

**Deliverables**
- Running dev environment, repo with CI green on an empty test.
- Technical architecture doc (1–2 pages: layers, folders, schema diagram).
- Initial SQLite schema + first Alembic migration.

**Suggested folder structure**
```
fitness_app/
├── app/
│   ├── main.py            # Kivy app entry point
│   ├── models/            # SQLAlchemy ORM models
│   ├── repositories/      # Data access (repository pattern)
│   ├── services/          # Business logic (goal calc, stats)
│   ├── ui/
│   │   ├── screens/       # One file per screen
│   │   ├── components/    # Reusable widgets
│   │   └── kv/            # .kv layout files
│   └── db/                # Session/connection, Alembic env
├── tests/
├── migrations/            # Alembic
├── data/                  # SQLite file, seed data
├── requirements.txt / pyproject.toml
└── README.md
```

---

## Phase 2 — Core Database & Models · Week 2 (29 Jun–5 Jul)

**Objectives**
- SQLAlchemy models: **Users, Exercises, Workouts, WorkoutSets, BodyMetrics, Goals** (all with UUID/timestamps/soft-delete).
- DB connection/session layer.
- Repository pattern + CRUD per entity.
- **Unit tests for every repository** (create/read/update/soft-delete).

**Deliverables**
- Functional local DB, data-access layer, seed data for exercises, **passing repository test suite.**

**Relationships to get right**
- `User 1—* Workout 1—* WorkoutSet *—1 Exercise`
- `User 1—* BodyMetric`, `User 1—* Goal`

---

## Phase 3 — UI Foundation · Week 3 (6–12 Jul)

**Objectives**
- App shell + screen navigation (KivyMD `MDScreenManager` + bottom nav bar — the standard Android pattern).
- Reusable components: card, list item, form field, section header, empty-state.
- Screens (stubs, wired to nav): Dashboard, Workout Log, Exercise Library, Progress, Settings.
- **Touch-first from the start:** finger-sized tap targets (≥48dp), scrollable lists, on-screen-keyboard-aware forms. Test on a real device this week, not just the desktop preview.

**Deliverables**
- Working navigation between all screens, UI component library, consistent theme (colors/typography defined once), **verified rendering on a physical Android phone.**

---

## Phase 4 — Exercise Library · Week 4 (13–19 Jul)

**Objectives**
- Exercise CRUD (management), search, and categories/muscle groups.
- Exercise selection component (reused by workout logging next week).

**Deliverables**
- Browsable/searchable exercise catalogue, selection flow, tests.

---

## Phase 5 — Workout Logging · Weeks 5–6 (20 Jul–2 Aug)

**Week 5 — Create flow**
- New-workout flow → add exercises → record sets/reps/weight → save session.
- Local persistence + workout history storage.

**Week 6 — Management + BUFFER**
- Edit workout, delete workout (soft-delete), input validation.
- **This week doubles as schedule buffer** — if earlier phases slipped, absorb it here.

**Deliverables**
- Complete workout logging + management module, history view, tests.

---

## Phase 6 — Progress Tracking · Weeks 7–8 (3–16 Aug)

**Week 7 — Body metrics**
- Weight logging, body measurements logging, historical storage + tests.

**Week 8 — Charts & analytics**
- Pick chart approach (garden.graph / Matplotlib embed).
- Weight-trend chart, workout-consistency metrics, progress summaries.

**Deliverables**
- Body-metrics module, progress dashboard with at least one trend chart.

---

## Phase 7 — Goals System · Week 9 (17–23 Aug)

**Objectives**
- Goal creation (e.g. target weight, workouts/week), progress tracking, completion logic.
- Goal widgets for the dashboard.

**Deliverables**
- Goal management system + dashboard goal widgets + tests.

---

## Phase 8 — Dashboard & UX · Week 10 (24–30 Aug)

**Objectives**
- Assemble final dashboard: today's workout, weekly activity, weight summary, active goals, progress highlights.
- Navigation polish, UX refinement, empty/loading/error states.

**Deliverables**
- Complete dashboard pulling live data from all modules.

---

## Phase 9 — Testing & Optimisation · Week 11 (31 Aug–6 Sep)

> Because you tested as you built, this is **hardening**, not first testing.

**Objectives**
- Full regression run, DB integrity checks, UI walkthrough of every flow.
- Query optimisation (indexes on FKs, `user_id`, dates), profiling.
- **Add: data export/backup** (SQLite → file). Users expect this; it's cheap.
- **Secondary buffer week.**

**Deliverables**
- Bug fixes, improved stability, optimised queries, backup feature.

---

## Phase 10 — MVP Release Prep · Week 12 (7–13 Sep)

**Objectives**
- Final bug-fix pass, user-acceptance testing (run through every user story).
- Documentation: user guide + technical docs.
- **Packaging: Buildozer → signed Android App Bundle (`.aab`)** for Google Play (plus an `.apk` for direct install/testing).
- Create app icon + splash screen, set the app id/version, generate a signing key (**back it up — losing it blocks future updates**).
- Optional: closed testing track on Google Play before public release.

**Deliverables**
- MVP release candidate (signed `.aab`/`.apk`), user guide, technical documentation.

---

## MVP scope (delivered by 13 Sep)

- **User:** profile · **Exercises:** catalogue · **Workouts:** create/edit/delete/history
- **Body metrics:** weight + measurements · **Progress:** charts + trends
- **Goals:** create + monitor · **Storage:** SQLite via SQLAlchemy + Alembic
- **Platform:** installable Android app (signed `.aab`/`.apk`)
- **Added by this review:** data export/backup, sync-ready schema, migrations, CI

---

## Post-MVP roadmap

| Phase | When | Notes |
|---|---|---|
| **iOS port** (`kivy-ios`, App Store) | When Mac access exists | **Blocked on a Mac + Apple Developer ($99/yr).** Same Python codebase; mostly a build/packaging + UI-polish effort. Budget ~2–3 wk. |
| **11 — API** (FastAPI, Pydantic, JWT) | Sep–Oct 2026 (4 wk) | Reuse the repository layer behind the API. |
| **12 — PostgreSQL migration** | Oct 2026 (2 wk) | Alembic makes this routine; swap the connection string + migrate. |
| **13 — Sync engine** (offline-first, conflict resolution, multi-device) | Oct–Nov 2026 (3–4 wk) | Pays off the UUID + timestamp + soft-delete work done in Week 1. |

---

## Timeline at a glance

| Milestone | Date |
|---|---|
| Project start | 22 Jun 2026 |
| Database complete | 5 Jul 2026 |
| UI framework complete | 12 Jul 2026 |
| Workout logging complete | 2 Aug 2026 |
| Progress tracking complete | 16 Aug 2026 |
| Goals system complete | 23 Aug 2026 |
| Dashboard complete | 30 Aug 2026 |
| Hardening complete | 6 Sep 2026 |
| **MVP release** | **13 Sep 2026** |
| Cloud/sync version | Nov 2026 |

---

## Summary of changes vs. the original plan

1. **Test continuously** — tests ship with each feature, not deferred to weeks 11–12.
2. **Alembic from Day 1** — makes the Postgres migration cheap.
3. **Sync-ready schema** (UUID PKs, timestamps, soft-delete) — the biggest one; enables Phase 13 without a rewrite.
4. **Named the target platform** — **Android-first mobile MVP** (touch UI, WSL2 + Buildozer); **iOS deferred** because it requires a Mac you don't yet have. Same Python codebase serves both later.
5. **KivyMD** over raw Kivy — faster, better-looking, touch-first UI.
6. **Buffer weeks** — Weeks 6 & 11 absorb slippage.
7. **Units decision + data export + CI/linting** added up front.
