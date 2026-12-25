import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from study_tracker import add_session, format_minutes, load_sessions, totals_by_subject


class StudyTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.temp_dir.name, "study_data.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_load_session(self):
        add_session("Python", 45, self.data_file)
        self.assertEqual(load_sessions(self.data_file), [{"subject": "Python", "minutes": 45}])

    def test_totals_by_subject(self):
        add_session("Python", 45, self.data_file)
        add_session("Python", 30, self.data_file)
        add_session("English", 20, self.data_file)
        totals = totals_by_subject(load_sessions(self.data_file))
        self.assertEqual(totals, {"Python": 75, "English": 20})

    def test_rejects_invalid_input(self):
        with self.assertRaises(ValueError):
            add_session("", 30, self.data_file)
        with self.assertRaises(ValueError):
            add_session("Python", 0, self.data_file)

    def test_format_minutes(self):
        self.assertEqual(format_minutes(45), "45m")
        self.assertEqual(format_minutes(60), "1h 0m")
        self.assertEqual(format_minutes(135), "2h 15m")


if __name__ == "__main__":
    unittest.main()
