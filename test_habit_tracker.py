import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
APP = ROOT / "habit_tracker.py"


class HabitTrackerCliTests(unittest.TestCase):
    def run_cli(self, data_file, *args):
        env = os.environ.copy()
        env["HABIT_TRACKER_FILE"] = str(data_file)
        return subprocess.run(
            [sys.executable, str(APP), *args],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
        )

    def test_add_habit_and_list_it(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data_file = Path(tmpdir) / "habits.json"

            add_result = self.run_cli(data_file, "add", "Drink water")
            self.assertEqual(add_result.returncode, 0, add_result.stderr)

            list_result = self.run_cli(data_file, "list")
            self.assertEqual(list_result.returncode, 0, list_result.stderr)
            self.assertIn("Drink water", list_result.stdout)

    def test_done_today_gives_streak_of_one(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data_file = Path(tmpdir) / "habits.json"

            add_result = self.run_cli(data_file, "add", "Drink water")
            self.assertEqual(add_result.returncode, 0, add_result.stderr)

            done_result = self.run_cli(data_file, "done", "Drink water")
            self.assertEqual(done_result.returncode, 0, done_result.stderr)

            streak_result = self.run_cli(data_file, "streak", "Drink water")
            self.assertEqual(streak_result.returncode, 0, streak_result.stderr)
            self.assertIn("1", streak_result.stdout)

    def test_list_when_no_habits_exist(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            data_file = Path(tmpdir) / "habits.json"

            result = self.run_cli(data_file, "list")

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("no habits", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
