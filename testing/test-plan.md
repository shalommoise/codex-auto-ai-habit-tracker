# Test Plan

## Test Scope

- CLI behavior for `add`, `list`, `done`, and `streak`.
- Local JSON persistence through the `HABIT_TRACKER_FILE` override.
- Empty data behavior when no habits have been added.

## Test Approach

- Use Python standard library `unittest`.
- Run the app through subprocess calls to `habit_tracker.py`.
- Give each test a temporary JSON data file so tests do not share state.
- Assert return codes and key readable output only.

## Assumptions

- The Engineer Agent will create `habit_tracker.py` in the repository root.
- Commands run as `python habit_tracker.py <command> [args...]`.
- Habit names with spaces are passed as one CLI argument by the shell or subprocess.
- Today's completion is based on the local date used by the app.

## What Is Not Tested

- Invalid JSON or malformed data file handling.
- Duplicate habit handling.
- Case-insensitive matching.
- Long streaks across multiple dates.
- Help and unknown command output.

## Agent Status

STATUS: APPROVED
