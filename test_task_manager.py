import json
import tempfile
import unittest
from pathlib import Path

from task_manager import TaskManager


class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "tasks.json"
        self.manager = TaskManager(self.data_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_and_list_tasks_persists_all_fields_and_increments_ids(self):
        first = self.manager.create_task("Plan demo", "Prepare slides", "Asha", "high")
        second = self.manager.create_task("Test app", "Check menus", "Mina", "Medium")

        self.assertEqual(first["id"], "T001")
        self.assertEqual(first["status"], "Pending")
        self.assertEqual(second["id"], "T002")
        self.assertEqual(self.manager.list_tasks(), [first, second])
        self.assertEqual(json.loads(self.data_file.read_text(encoding="utf-8")), [first, second])

    def test_update_status_and_unknown_task(self):
        task = self.manager.create_task("Plan demo", "Prepare slides", "Asha", "Low")

        updated = self.manager.update_status(task["id"], "in progress")

        self.assertEqual(updated["status"], "In Progress")
        self.assertEqual(self.manager.list_tasks()[0]["status"], "In Progress")
        self.assertIsNone(self.manager.update_status("T999", "Completed"))

    def test_rejects_invalid_priority_and_status(self):
        with self.assertRaises(ValueError):
            self.manager.create_task("Plan demo", "Prepare slides", "Asha", "Urgent")
        with self.assertRaises(ValueError):
            self.manager.update_status("T001", "Started")


if __name__ == "__main__":
    unittest.main()
