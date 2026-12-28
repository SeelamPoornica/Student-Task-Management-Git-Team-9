# Student-Task-Management-Git-Team-9

## Student Task Manager

A small Python command-line application for a two-member student team. It lets
you create tasks, display all saved tasks, and update a task's completion
status. Tasks are stored in `tasks.json` so they remain available after the
program exits.

Each task has an automatically assigned ID, title, description, assigned
student, priority (`Low`, `Medium`, or `High`), and status (`Pending`,
`In Progress`, or `Completed`).

### Run the application

Requires Python 3; no additional packages are needed.

```bash
python3 task_manager.py
```

Choose **Create task** to enter a task and assign it to either team member,
**Display all tasks** to review the saved task list, or **Update task status**
to change a task by ID.

### Team Git collaboration

1. Both students clone the repository and create separate branches for their
   work (for example, `feature/task-report`).
2. Commit and push work to the student's branch; do not make shared changes
   directly on `main`.
3. Open a pull request targeting `main` and request the other student as a
   reviewer.
4. The reviewer checks the complete diff, leaves comments or requests changes,
   and approves when ready. Merge only after review.
5. To assign a task to the other student in the app, create it with their name
   in **Assigned student**. To collaborate on GitHub, a repository admin must
   also add them as a collaborator in repository settings.

Run the tests with:

```bash
python3 -m unittest -v
```
