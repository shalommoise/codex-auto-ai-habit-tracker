# API Design

## CLI Commands

- `python habit_tracker.py add <habit name>`
- `python habit_tracker.py list`
- `python habit_tracker.py done <habit name>`
- `python habit_tracker.py streak <habit name>`
- `python habit_tracker.py help`

## Inputs

- Habit names are required for `add`, `done`, and `streak`.
- Habit matching is case-insensitive.
- Preserve the first entered casing for display.
- Names with spaces are supported when quoted or passed as multiple trailing arguments.
- Empty or whitespace-only habit names are invalid.

## Outputs

- `add`: prints that the habit was added.
- `list`: prints one line per habit with name and current streak.
- `done`: prints that today's completion was recorded.
- `streak`: prints the selected habit's current streak.
- `help`: prints available commands and brief usage.
- Empty `list`: prints a clear message that no habits exist.

## Error Behavior

- Duplicate `add` uses case-insensitive matching, prints an error, and exits non-zero.
- Unknown habit for `done` or `streak` prints an error and exits non-zero.
- Repeating `done` for the same habit today prints that it was already completed and exits zero.
- Unknown command, missing arguments, invalid JSON, or invalid data shape prints a short error and exits non-zero.
