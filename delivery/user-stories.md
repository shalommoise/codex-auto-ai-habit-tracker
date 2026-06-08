# User Stories

## Workflow Gate

- Finance review: approved.
- Technical architecture: approved.
- Delivery backlog can proceed to the Tester Agent.

## Stories

### Add A Habit

- As a local CLI user, I want to add a named habit so I can start tracking it.
- Habit names may include spaces.
- Duplicate names should be rejected using case-insensitive matching.

### List Habits

- As a local CLI user, I want to list saved habits so I can inspect what is being tracked.
- Each listed habit should show its display name and current streak count.
- An empty list should show a clear no-habits message.

### Mark Today Complete

- As a local CLI user, I want to mark a habit complete for today so my daily progress is recorded.
- Completing the same habit twice on the same day should not increase the streak.
- Unknown habit names should return a clear error.

### View Basic Streak

- As a local CLI user, I want to view a habit's current streak so I can see consecutive completions ending today.
- If today is not completed, the current streak should be `0`.
- Missing any date should break the streak.

## Agent Status

STATUS: APPROVED
