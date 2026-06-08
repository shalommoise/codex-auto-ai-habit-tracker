# Build Decisions

## Implementation Choices

- Kept all application logic in `habit_tracker.py`.
- Used only the Python standard library.
- Stored data as a JSON object with a top-level `habits` list.
- Used `HABIT_TRACKER_FILE` when set.
- Used `habit_data.json` as the default local file because the Engineer prompt lists it under required behavior.
- Matched habit names case-insensitively while preserving the original display name.
- Calculated streaks from unique completion dates ending on today's local date.

## Tradeoffs

- Error handling is intentionally small: invalid JSON, invalid shape, unknown habits, duplicates, and invalid usage return readable messages and non-zero exit codes.
- The CLI does not create parent directories for custom data paths.
- Repeating `done` for a habit already completed today reports success without rewriting the data file.

## Deviations From Approved Docs Or Tests

- The technical and delivery docs mention `habits.json` as the default file, but the Engineer prompt requires `habit_data.json`. The implementation follows the Engineer prompt. Tests use `HABIT_TRACKER_FILE`, so this does not affect the required verification.
