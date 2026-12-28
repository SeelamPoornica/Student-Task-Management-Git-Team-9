import json
from pathlib import Path


STATUSES = ("Pending", "In Progress", "Completed")
PRIORITIES = ("Low", "Medium", "High")


class TaskManager:
    def __init__(self, data_file="tasks.json"):
        self.data_file = Path(data_file)

    def _load_tasks(self):
        if not self.data_file.exists():
            return []
        with self.data_file.open(encoding="utf-8") as file:
            tasks = json.load(file)
        if not isinstance(tasks, list) or any(not isinstance(task, dict) for task in tasks):
            raise ValueError(f"{self.data_file} must contain a JSON list of tasks.")
        return tasks

    def _save_tasks(self, tasks):
        with self.data_file.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2)
            file.write("\n")

    def create_task(self, title, description, assigned_student, priority):
        title = title.strip()
        description = description.strip()
        assigned_student = assigned_student.strip()
        priority = priority.strip().title()
        if not title or not description or not assigned_student:
            raise ValueError("Title, description, and assigned student are required.")
        if priority not in PRIORITIES:
            raise ValueError(f"Priority must be one of: {', '.join(PRIORITIES)}.")

        tasks = self._load_tasks()
        numbers = [
            int(task["id"][1:])
            for task in tasks
            if isinstance(task.get("id"), str)
            and task["id"].startswith("T")
            and task["id"][1:].isdigit()
        ]
        task = {
            "id": f"T{max(numbers, default=0) + 1:03d}",
            "title": title,
            "description": description,
            "assigned_student": assigned_student,
            "priority": priority,
            "status": "Pending",
        }
        tasks.append(task)
        self._save_tasks(tasks)
        return task

    def list_tasks(self):
        return self._load_tasks()

    def update_status(self, task_id, status):
        status = status.strip().title()
        if status not in STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(STATUSES)}.")

        tasks = self._load_tasks()
        for task in tasks:
            if task.get("id", "").casefold() == task_id.strip().casefold():
                task["status"] = status
                self._save_tasks(tasks)
                return task
        return None


def _show_tasks(manager):
    tasks = manager.list_tasks()
    if not tasks:
        print("\nNo tasks have been added yet.")
        return
    print()
    for task in tasks:
        print(
            f'{task["id"]} | {task["title"]} | Assigned to: {task["assigned_student"]} '
            f'| Priority: {task["priority"]} | Status: {task["status"]}'
        )
        print(f'  Description: {task["description"]}')


def main():
    manager = TaskManager()
    while True:
        print("\nStudent Task Manager")
        print("1. Create task")
        print("2. Display all tasks")
        print("3. Update task status")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                task = manager.create_task(
                    input("Task title: "),
                    input("Description: "),
                    input("Assigned student: "),
                    input("Priority (Low/Medium/High): "),
                )
                print(f'Task {task["id"]} created.')
            elif choice == "2":
                _show_tasks(manager)
            elif choice == "3":
                task_id = input("Task ID: ")
                status = input("New status (Pending/In Progress/Completed): ")
                task = manager.update_status(task_id, status)
                if task:
                    print(f'Task {task["id"]} status updated to {task["status"]}.')
                else:
                    print(f"Task {task_id.strip()} was not found.")
            elif choice == "4":
                print("Goodbye.")
                break
            else:
                print("Please choose 1, 2, 3, or 4.")
        except (ValueError, json.JSONDecodeError) as error:
            print(f"Could not complete the request: {error}")


if __name__ == "__main__":
    main()
