# Code Structure

## Expected Files

- `habit_tracker.py`: CLI entry point and all app logic.
- `habits.json`: default local data file created only when the app saves data.
- `tests/`: may be added later by the Tester Agent; not created in this step.

## Module Responsibilities

- `main(argv=None)`: parse command input, call handlers, print output, and return an exit code.
- `get_data_file()`: return `HABIT_TRACKER_FILE` when set, otherwise `habits.json`.
- `load_data(path)`: load JSON data, returning an empty structure when the file is missing.
- `save_data(path, data)`: write JSON with readable indentation.
- `find_habit(data, name)`: match habits case-insensitively.
- `calculate_streak(completions, today=None)`: compute the current streak from completion dates.
- Command handlers: add, list, done, streak, and help.

## Command Handling Approach

- Commands are the first CLI argument.
- Habit names are one or more remaining arguments joined with spaces.
- Quoted names are supported by the user's shell, for example `python habit_tracker.py add "Drink water"`.
- Unknown commands print help text and return a non-zero exit code.
- Invalid command usage prints a short error plus help text and returns a non-zero exit code.
