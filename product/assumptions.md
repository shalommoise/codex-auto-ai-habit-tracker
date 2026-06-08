# Assumptions

## Product Assumptions

- The habit tracker is a small CLI app, not a polished consumer product.
- The MVP only needs the commands listed in the product document.
- Streaks are calculated from local completion dates.
- The app can use a simple local data file.

## User Assumptions

- The user runs the app on one local machine.
- The user is comfortable with terminal commands.
- The user accepts plain text output.
- The user does not need multi-user support.

## Constraint Assumptions

- No database, web framework, Docker setup, CI/CD, or unnecessary dependency.
- Implementation should prefer simple Python and local files.
- Data should be easy to inspect manually.
- The sandbox should stay small enough for agent review.
- The sandbox MVP effort cap is one small Engineer Agent implementation pass.
- No monetization is required.

## Risks Or Unknowns

- Streak behavior needs a precise rule for missed days.
- Habit name matching could be confusing if case and spaces are not defined.
- Local file corruption handling may need a simple error path.
- Date handling should avoid unexpected timezone complexity.

## Finance Revision Notes

- Added a clear sandbox MVP effort cap.
- Added an explicit statement that monetization is not required.
- Added a simple sandbox success metric: review, test, and implement the local CLI app without extra services or unnecessary dependencies.

STATUS: APPROVED
