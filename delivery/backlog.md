# Backlog

## Prioritized Items

1. Implement the `add <habit name>` command.
2. Implement local JSON persistence in `habits.json`, with `HABIT_TRACKER_FILE` override support.
3. Implement the `list` command with streak counts.
4. Implement the `done <habit name>` command for today's completion.
5. Implement the `streak <habit name>` command.
6. Implement `help`, invalid usage, and unknown command output.
7. Handle invalid or malformed data files with clear non-zero errors.

## Must-Haves

- One Python file: `habit_tracker.py`.
- Standard library only.
- Commands run as `python habit_tracker.py <command> [args...]`.
- Habit matching is case-insensitive.
- Original habit casing is preserved for display.
- Names with spaces are supported from trailing CLI arguments.
- Completion dates are stored as ISO `YYYY-MM-DD` strings.
- Completion dates remain unique and sorted.
- Missing data file behaves like an empty habit list.

## Explicit Non-Goals

- No production polish beyond readable CLI output.
- No database, web framework, Docker setup, CI/CD, accounts, sync, reminders, charts, packaging, or installer.
- No delete, rename, export, backup, notifications, analytics, or configuration UI.
- No production code in this User Stories Agent step.
- No tests in this User Stories Agent step.
