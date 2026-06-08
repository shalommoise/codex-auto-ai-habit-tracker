# Acceptance Criteria

## Add A Habit

- `python habit_tracker.py add Drink water` creates one habit named `Drink water`.
- Adding an existing habit with different casing exits non-zero and prints a clear duplicate message.
- Empty or whitespace-only names exit non-zero.

## List Habits

- `python habit_tracker.py list` prints one line per habit with the habit name and current streak.
- When no habits exist, output clearly says there are no habits.
- Listing does not modify the data file.

## Mark Today Complete

- `python habit_tracker.py done Drink water` records today's ISO date for the matching habit.
- Running `done` twice for the same habit today exits zero and reports it was already completed.
- Unknown habits exit non-zero and print a clear error.

## View Basic Streak

- `python habit_tracker.py streak Drink water` prints the selected habit's current streak.
- The current streak counts consecutive completed days ending today.
- If today is not completed, the current streak is `0`.

## CLI Behavior Expectations

- `help` prints available commands and brief usage.
- Unknown commands print help text and exit non-zero.
- Missing required arguments print a short error, then help text, and exit non-zero.
- All user-facing output is plain text and easy to inspect manually.
- Data loads from `HABIT_TRACKER_FILE` when set, otherwise `habits.json`.

## Edge Cases For Tester Agent

- Missing data file.
- Invalid JSON file.
- Wrong JSON shape.
- Duplicate habit names with different casing.
- Habit names with spaces.
- Repeated completion on the same date.
- Streak breaks when yesterday or another required date is missing.
- Completion dates are de-duplicated and sorted.

## Agent Status

STATUS: APPROVED
