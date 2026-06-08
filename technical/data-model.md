# Data Model

## Habit Record Shape

- Each habit is an object with:
  - `name`: original display name entered by the user.
  - `completions`: list of completion dates.

Example:

```json
{
  "habits": [
    {
      "name": "Drink water",
      "completions": ["2026-06-07", "2026-06-08"]
    }
  ]
}
```

## Completion Date Storage

- Store dates as ISO strings in `YYYY-MM-DD` format.
- Store at most one completion per habit per date.
- Keep completion dates sorted ascending after each save.

## Streak Calculation Rule

- Current streak counts consecutive completed days ending today.
- If today is not completed, current streak is `0`.
- Duplicate completion dates do not increase the streak.
- Missing any date breaks the streak.

## Local File Format

- JSON object with a top-level `habits` list.
- Missing file means `{"habits": []}`.
- Empty file, invalid JSON, or wrong shape should produce a clear error and avoid overwriting the file.
