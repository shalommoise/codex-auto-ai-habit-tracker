# Architecture

## Architecture Summary

- Build a tiny Python command-line app in one implementation file.
- Use only the Python standard library.
- Keep all state in one local JSON file.
- Expose simple commands for add, list, done, streak, and help.

## Runtime Approach

- Run with `python habit_tracker.py <command> [args...]`.
- Implement command parsing with `sys.argv` or `argparse`.
- Use `datetime.date.today()` for today's local date.
- Keep functions importable so the Tester Agent can call command logic directly.

## Storage Approach

- Default data file: `habits.json` in the current working directory.
- Test override: if `HABIT_TRACKER_FILE` is set, read and write that path instead.
- Create the JSON file on first write.
- Treat a missing file as an empty habit list.

## Constraints

- No database.
- No web framework.
- No external dependencies.
- No Docker, CI/CD, accounts, sync, reminders, charts, or packaging.
- Keep behavior small enough for one Engineer Agent pass.

## Agent Status

STATUS: APPROVED
