
## Changelog - WebScraping


### v0.3.45 - 13th December 2026

- Updated the changelog pre-commit guards:
  - `.pre-commit-scripts/check_changelog_headers.sh`: deleting one copy
    of a version entry that appears twice in the staged changelogs no
    longer counts as overwriting it.
  - `.pre-commit-scripts/check_version_changelog.sh`: also checks a
    version bump in the root `CMakeLists.txt`.


### v0.3.44 - 13th December 2026

- Added tests for the helpers in `scripts/playwright_tutorial.py`.
  Before, `tests/unit/` was empty and pytest exited with code 5:
  - `tests/unit/test_playwright_tutorial.py`: 8 tests with a stand-in
    page, covering the link limit, the text cut-offs, the button label
    fallback and skipped empty headings.
  - `tests/integration/test_playwright_tutorial.py`: 4 tests on real
    headless Chromium with a local HTML page (no network). They skip
    when the browser is not installed.
- Updated `pyproject.toml`: pytest imports from `scripts/` and knows the
  `integration` mark.
- Fixed the log format in `scripts/playwright_tutorial.py`: each line
  now shows its level next to the time.
- Updated `.claude/rules/testing.md`: the command for the integration
  tests.


### v0.3.43 - 13th December 2026

- Updated `.claude/rules/committing.md` from programme: the
  sentence about committing `uv.lock` in the lock-file step is
  rewrapped to the line length. No wording changed.


### v0.3.42 - 13th December 2026

- Rotated changelog: archived 2 entries to `changelog/2026.md`.


### v0.3.41 - 12th December 2026

- Added `.pre-commit-scripts/check_lock_version.py` and a
  `check-lock-version` hook in `.pre-commit-config.yaml`: it
  refuses a commit whose staged `uv.lock` records a different
  version for this project than `pyproject.toml`.
- `.claude/rules/committing.md`: user-facing changes now update
  the `docs/` page, with `README.md` kept as a short overview
  that links to it. The "Sync the lock file" step now says every
  version bump updates `uv.lock`'s own version line in the same
  commit, using `check_lock_version.py --fix` on a non-code bump.


### v0.3.40 - 25th October 2026

- Rotated changelog: archived 2 entries to `changelog/2026.md`.


### v0.3.39 - 22nd October 2026

- `.claude/rules/committing.md`: synced the trimmed canonical
  from programme (7.9k to 5.5k characters, same headings and
  instructions) to cut the instruction text loaded per session.


### v0.3.38 - 16th October 2026

- Rotated changelog: archived 2 entries to `changelog/2026.md`.


### v0.3.37 - 13th October 2026

- `CLAUDE.md` `## Core Rules`: removed "Update CLAUDE.md Each
  Iteration". Self-Improvement already says to update the file
  when a rule changes. Periodic Reviews is now rule 3. Pushed from
  `programme` v4.159.10.


### v0.3.36 - 28th September 2026

- Rotated changelog: archived 2 entries to `changelog/2026.md`.


### v0.3.35 - 27th September 2026

- `.claude/rules/committing.md`/`versioning.md`: pulled programme's
  canonical trim (2026-09-27 context-budget pass) — shorter
  Concurrent-Sessions wording, one fewer commit-message example, and
  the stale PEP-735 `uv pip install -e ".[dev]"` wording fixed. No
  behavior change.
- `scripts/pre-commit.sh`: fixed CRLF line endings that silently
  disabled `set -e` and broke `uv run pytest`'s dev-extra install;
  now runs `uv run --extra dev pytest` and treats pytest's "no tests
  collected" exit code (5) as a pass instead of a block, since
  `tests/unit/` has never held a test file in this tutorial repo.
  Found while committing this same entry — every prior commit must
  have gone through outside Claude Code's Bash tool, since this hook
  would have blocked all of them.


### v0.3.34 - 31st July 2026

- Rotated changelog: archived 2 entries to `changelog/2026.md`.


### v0.3.33 - 30th July 2026

- Pruned the stale `Read(credentials/**)` deny from `.claude/settings.json`
  (superseded by the git-aware `block-read-secrets` hook, fleet-wide
  `push_to_projects.py --types projectperms` sync).


### v0.3.32 - 28th July 2026

- Rotated changelog: archived 6 entries to `changelog/2026.md`.


### v0.3.31 - 27th July 2026

- Updated `.claude/rules/committing.md` from canonical: added a
  "Concurrent Sessions" section covering the cross-session
  commit-pollution hazard (check `git status --porcelain`
  immediately before every commit, stage by name, diff before
  re-shipping a change another session already committed).


### v0.3.30 - 26th July 2026

- Added `pre-commit>=4.2.0` to `dev` extras in `pyproject.toml`. The
  repo already ships a `.pre-commit-config.yaml`, but had no local
  `pre-commit` binary to install its own hook — surfaced while
  fleet-wide re-running `precommit_hooks.py` uncovered this repo's
  hook could never be installed against its own venv.


### v0.3.29 - 25th July 2026

- Fixed `notebooks/parse_html.ipynb`: replaced 2 bare `except:`
  clauses (cell 21, lines ~10 and ~48) with `except Exception:`,
  resolving `ruff check`'s `E722` errors without changing behavior.


### v0.3.28 - 25th July 2026

- Updated `.claude/rules/committing.md` from canonical: clarifies that
  a lock file's self-referential version drifting by a patch after a
  non-code bump is expected and harmless — not something to chase
  across repos.


### v0.3.27 - 25th July 2026

- Added `[tool.ruff.lint] select = ["E4", "E7", "E9", "F"]` to
  `pyproject.toml`, pinning ruff's default rule set explicitly
  (verified via `ruff check --show-settings` against the project's
  locked 0.15.9 — identical enabled-rule list before and after). A
  future ruff release can no longer silently turn on new default
  rules underneath the project. Part of a fleet-wide pass; see
  programme's backlog and v4.91.1/v4.92.0.


### v0.3.26 - 24th July 2026

- `CLAUDE.md`: replaced the superseded **Core Rules** periodic-review
  trigger with the backlog-depth rule — when `/backlog` shows fewer
  than 5 open items, propose `/scan`, `/improvements`, and `/prune`.
  The old "Every 6-7 versions" cadence also named `/refactor` and
  `/optimize`, neither of which is a real skill. Pushed from the
  programme registry via `sync-config --types section`.


### v0.3.25 - 24th July 2026

- Updated `.claude/rules/committing.md`: adds the canonical
  `Pull First — Before Any Work` section — `git pull` is the first step
  of every session, run before reading, planning, or editing, not just
  before pushing. Synced from the programme registry (rule v1.4).


### v0.3.24 - 24th July 2026

- Updated `.claude/rules/committing.md` from canonical: `uv.lock` is
  committed whenever it changed, and a lock-only diff takes no version
  bump or changelog entry (bumping `pyproject.toml` would push it ahead
  again and recreate the drift, so it never converges).


### v0.3.23 - 24th July 2026

- Updated `.pre-commit-config.yaml`: the ruff hooks now run
  `uv run --no-sync ruff` instead of `uvx ruff`.
  - `uvx` resolves whatever ruff PyPI serves that day, so the commit
    gate and this project's own lock-pinned ruff were different
    versions — and any upstream ruff release could change the enforced
    rule set with no local change. `uv run` uses this project's ruff,
    so local and commit-time linting always agree.
  - `--no-sync` is required, not an optimization: a bare `uv run`
    re-syncs first, which on a version-bump commit rewrites `uv.lock`
    mid-hook and leaves pre-commit's stash/restore cycle fighting its
    own linter. Verified in programme v4.83.1.
  - `ruff format` loses its `.` argument: pre-commit already passes the
    staged files, and a literal `.` overrode that to format the whole
    tree.
  - Pushed from programme's canonical `python-base` skeleton (v4.83.1).


### v0.3.22 - 3rd July 2026

- Synced the canonical `check-version-changelog` pre-commit guard:
  manifests under `reservations/` are now excluded from the
  version-changelog check (defensive package-name placeholders carry
  their own versions, independent of the app release).


### v0.3.21 - 20th June 2026

- Added `scripts/changelog-add.sh` (safe changelog-prepend helper) and the `check-version-changelog` pre-commit guard, distributed in the programme fleet rollout.
- Restored `.pre-commit-scripts/check_unstaged_claude.py` and removed the
  stray `.pre-commit-scripts/` `.gitignore` entry so local hook scripts
  are tracked like the rest of the fleet.


### v0.3.20 - 14th June 2026

- Added the `check-changelog-headers` pre-commit guard
  (`.pre-commit-scripts/check_changelog_headers.sh` + the `.pre-commit-config.yaml`
  stanza): blocks a changelog edit that overwrites an existing version
  header (the bug that silently lost manifold's `v0.1.35`).


### v0.3.19 - 8th June 2026

- Synced reworded `versioning.md` changelog-prepend guidance from programme — insert a new entry above the top header instead of replacing it.


### v0.3.18 - 4th June 2026

- Synced `.claude/rules/committing.md` from the programme registry: step 6 now scopes `uv.lock` regeneration to code-related bumps only — non-code patch bumps (`.claude/` config, docs, changelog, rule syncs) skip `uv lock`.


### v0.3.17 - 3rd June 2026

- Synced `.claude/rules/testing.md` from the programme registry: added the SQLite-backed fixtures pointer to the session-scoped template pattern (see the shared `testing-python` rule).


### v0.3.16 - 1st June 2026

- Updated `.claude/rules/committing.md`: no-parallel-git-command rule and `-m` flag guidance.


### v0.3.15 - 10th May 2026

- Synced canonical `testing.md` from `programme` v2.55.2 (blank line trim before `## Running Tests` section).


### v0.3.14 - 9th May 2026

- Added `When to Skip Tests` section to `.claude/rules/committing.md`: explicit allowlist (markdown, version bump, lock file, `.claude/` config, `CLAUDE.md`) of diffs where tests can be safely skipped.


### v0.3.13 - 9th May 2026

- Updated `.claude/rules/versioning.md` (1.0 → 1.1): rewrote changelog-format section to fix rule/example contradiction; threshold now stated as "3+ top-level bullets touching the same module → group under a parent"; sub-bullet patterns reorganised; added "When NOT to group" section. Synced from programme v2.52.144.
