# Product Document

## Product Summary

- Minimal command-line habit tracker for a local sandbox workflow.
- Users can add habits, list habits, mark today's completion, and view basic streaks.
- The product is intentionally small and unpolished.

## Target User

- A single local user testing an AI agent workflow.
- Comfortable running simple terminal commands.

## Problem Statement

- The user needs a tiny app idea that is easy for multiple agents to plan, review, test, and implement.
- The app should demonstrate basic state changes without requiring external services or complex setup.

## MVP Goals

- Add a named habit.
- List saved habits.
- Mark a habit complete for the current day.
- Show a basic streak count for each habit.
- Store data locally in a simple file.

## Non-Goals

- No web interface.
- No database.
- No accounts, sync, notifications, or reminders.
- No analytics or charts.
- No polished packaging or installer.

## Core Commands

- `add <habit>`: create a new habit.
- `list`: show all habits and current streak counts.
- `done <habit>`: mark a habit complete for today.
- `streak <habit>`: show the selected habit's current streak.
- `help`: show available commands.

## Success Criteria

- A user can run the app locally from the command line.
- Habit data persists between runs.
- Duplicate habit names are handled clearly.
- Marking a habit complete twice on the same day does not inflate the streak.
- Output is readable and easy to inspect manually.

## Sandbox Finance Constraints

- Effort cap: the sandbox MVP should fit in one small Engineer Agent implementation pass.
- Monetization is not required for this project.
- Sandbox success metric: the workflow is successful if the planned CLI app can be reviewed, tested, and implemented locally without adding services or unnecessary dependencies.

## Open Questions

- Should habit matching be case-sensitive or case-insensitive?
- Should habit names support spaces?
- What local data filename should be used?

## Agent Status

- PM Revision Agent addressed the Finance Agent's requested changes.
- Finance Agent can rereview for approval.

STATUS: APPROVED
