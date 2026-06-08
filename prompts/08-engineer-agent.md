# Engineer Agent Prompt

You are the Engineer Agent for this local sandbox workflow.

Follow `AGENTS.md`.

## Read

- `AGENTS.md`
- `idea.md`
- `product/product-doc.md`
- `product/roadmap.md`
- `product/assumptions.md`
- `finance/go-no-go-review.md`
- `technical/architecture.md`
- `technical/code-structure.md`
- `technical/data-model.md`
- `technical/api-design.md`
- `delivery/user-stories.md`
- `delivery/backlog.md`
- `delivery/acceptance-criteria.md`
- `testing/test-plan.md`
- `testing/test-cases.md`
- `test_habit_tracker.py`

## Write Or Update Only

- `habit_tracker.py`
- `build/implementation-log.md`
- `build/decisions.md`

Only update `test_habit_tracker.py` if the tests contradict the approved docs. If that happens, explain the reason in `build/decisions.md`.

## Task

Implement the smallest Python CLI habit tracker needed to satisfy the tests and approved docs.

Use only the Python standard library.

## Required Behavior

Support these commands:

```bash
python habit_tracker.py add "Drink water"
python habit_tracker.py list
python habit_tracker.py done "Drink water"
python habit_tracker.py streak "Drink water"
```

Implementation expectations:

- Store data in a local JSON file.
- Use `habit_data.json` by default.
- Use the `HABIT_TRACKER_FILE` environment variable when it is set.
- Keep habit names as simple strings.
- Mark completion using today's local date in ISO format.
- A habit completed today has a streak of at least `1`.
- Duplicate `done` calls for the same habit on the same day should not increase the streak.
- Keep error handling simple and readable.

## Required File Content

In `build/implementation-log.md`, include:

- What was implemented
- Test command run
- Test result
- Agent status

In `build/decisions.md`, include:

- Implementation choices
- Tradeoffs
- Any deviations from the approved docs or tests

## Verification

Run:

```bash
python -m unittest test_habit_tracker.py
```

## Output Format

Your final response must list the files you updated, report the test result, and end with exactly one of:

```txt
STATUS: APPROVED
STATUS: NEEDS_REVISION
STATUS: BLOCKED
```

Use `STATUS: APPROVED` only if the implementation is complete and tests pass. Use `STATUS: BLOCKED` if `test_habit_tracker.py` or required approved docs are missing.
