import json
import os
import sys
from datetime import date, timedelta
from pathlib import Path


DEFAULT_DATA_FILE = "habit_data.json"


class DataError(Exception):
    """Raised when the local habit data file cannot be used safely."""


def get_data_file():
    return os.environ.get("HABIT_TRACKER_FILE") or DEFAULT_DATA_FILE


def load_data(path):
    data_path = Path(path)
    if not data_path.exists():
        return {"habits": []}

    try:
        with data_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as exc:
        raise DataError(f"invalid JSON in {data_path}") from exc

    validate_data(data, data_path)
    return data


def validate_data(data, data_path):
    if not isinstance(data, dict) or not isinstance(data.get("habits"), list):
        raise DataError(f"invalid data shape in {data_path}")

    for habit in data["habits"]:
        if not isinstance(habit, dict):
            raise DataError(f"invalid habit record in {data_path}")
        if not isinstance(habit.get("name"), str):
            raise DataError(f"invalid habit name in {data_path}")
        completions = habit.get("completions")
        if not isinstance(completions, list):
            raise DataError(f"invalid completions list in {data_path}")
        for completion in completions:
            if not isinstance(completion, str):
                raise DataError(f"invalid completion date in {data_path}")
            try:
                date.fromisoformat(completion)
            except ValueError as exc:
                raise DataError(f"invalid completion date in {data_path}") from exc


def save_data(path, data):
    data_path = Path(path)
    with data_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
        file.write("\n")


def find_habit(data, name):
    target = name.casefold()
    for habit in data["habits"]:
        if habit["name"].casefold() == target:
            return habit
    return None


def calculate_streak(completions, today=None):
    current_day = today or date.today()
    if isinstance(current_day, str):
        current_day = date.fromisoformat(current_day)

    completed = set(completions)
    streak = 0

    while current_day.isoformat() in completed:
        streak += 1
        current_day -= timedelta(days=1)

    return streak


def parse_habit_name(args):
    name = " ".join(args).strip()
    if not name:
        raise ValueError("habit name is required")
    return name


def sorted_unique_dates(completions):
    return sorted(set(completions))


def help_text():
    return "\n".join(
        [
            "Usage:",
            "  python habit_tracker.py add <habit name>",
            "  python habit_tracker.py list",
            "  python habit_tracker.py done <habit name>",
            "  python habit_tracker.py streak <habit name>",
            "  python habit_tracker.py help",
        ]
    )


def command_add(data, data_file, args):
    name = parse_habit_name(args)
    if find_habit(data, name):
        print(f"Error: habit already exists: {name}", file=sys.stderr)
        return 1

    data["habits"].append({"name": name, "completions": []})
    save_data(data_file, data)
    print(f"Added habit: {name}")
    return 0


def command_list(data, args):
    if args:
        print("Error: list does not accept a habit name", file=sys.stderr)
        print(help_text(), file=sys.stderr)
        return 1

    if not data["habits"]:
        print("No habits exist.")
        return 0

    for habit in data["habits"]:
        streak = calculate_streak(habit["completions"])
        print(f"{habit['name']}: streak {streak}")
    return 0


def command_done(data, data_file, args):
    name = parse_habit_name(args)
    habit = find_habit(data, name)
    if habit is None:
        print(f"Error: unknown habit: {name}", file=sys.stderr)
        return 1

    today = date.today().isoformat()
    completions = set(habit["completions"])
    if today in completions:
        print(f"Already completed today: {habit['name']}")
        return 0

    completions.add(today)
    habit["completions"] = sorted_unique_dates(completions)
    save_data(data_file, data)
    print(f"Recorded today's completion for: {habit['name']}")
    return 0


def command_streak(data, args):
    name = parse_habit_name(args)
    habit = find_habit(data, name)
    if habit is None:
        print(f"Error: unknown habit: {name}", file=sys.stderr)
        return 1

    streak = calculate_streak(habit["completions"])
    print(f"{habit['name']}: {streak} day streak")
    return 0


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    command = args[0].casefold() if args else "help"
    command_args = args[1:] if args else []

    if command == "help":
        print(help_text())
        return 0

    if command not in {"add", "list", "done", "streak"}:
        print(f"Error: unknown command: {command}", file=sys.stderr)
        print(help_text(), file=sys.stderr)
        return 1

    data_file = get_data_file()
    try:
        data = load_data(data_file)
        if command == "add":
            return command_add(data, data_file, command_args)
        if command == "list":
            return command_list(data, command_args)
        if command == "done":
            return command_done(data, data_file, command_args)
        if command == "streak":
            return command_streak(data, command_args)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        print(help_text(), file=sys.stderr)
        return 1
    except DataError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
