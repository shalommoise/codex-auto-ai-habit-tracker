# Test Cases

## Add A Habit And List It

- Preconditions: temporary data file does not exist.
- Steps:
  - Run `python habit_tracker.py add "Drink water"`.
  - Run `python habit_tracker.py list`.
- Expected result:
  - Add exits with code `0`.
  - List exits with code `0`.
  - List output includes `Drink water`.

## Mark Complete And Show Streak

- Preconditions: temporary data file does not exist.
- Steps:
  - Run `python habit_tracker.py add "Drink water"`.
  - Run `python habit_tracker.py done "Drink water"`.
  - Run `python habit_tracker.py streak "Drink water"`.
- Expected result:
  - All commands exit with code `0`.
  - Streak output includes `1`.

## List When No Habits Exist

- Preconditions: temporary data file does not exist.
- Steps:
  - Run `python habit_tracker.py list`.
- Expected result:
  - List exits with code `0`.
  - Output clearly says no habits exist.
