# Personal To-Do List Application

A command-line Python application to create, view, edit, mark complete, and
delete tasks — organized by category, with data saved to a local JSON file
so your tasks persist between sessions.

Built for: **VaultofCodes Internship — Python Programming Domain — Project 4**

## Features

1. **Add Task** — enter a title, description, and pick a category
   (Work / Personal / Urgent / Other).
2. **View Tasks** — view all tasks, or filter by:
   - Completed tasks
   - Pending tasks
   - A specific category
3. **Mark Task Completed** — mark any task as done by its ID.
4. **Edit Task** — update a task's title, description, or category.
5. **Delete Task** — remove a task (with a confirmation prompt).
6. **Data Persistence** — all tasks are saved to `tasks.json` and
   automatically reloaded (and displayed) the next time you run the app.

## How to Run

Requires Python 3.7+ (no external libraries needed).

```bash
python todo.py
```

You'll see a menu like this:

```
==========================================
   📝  PERSONAL TO-DO LIST MANAGER  📝
==========================================
1. Add Task
2. View Tasks
3. Mark Task Completed
4. Edit Task
5. Delete Task
6. Exit
==========================================
```

Enter the number of the option you want and follow the prompts.

## Data Storage

Tasks are stored in `tasks.json` in this format:

```json
[
    {
        "task_id": 1,
        "title": "Complete Python project",
        "description": "Finish the to-do list app for internship",
        "category": "Work",
        "completed": false
    }
]
```

The file is created automatically the first time you add a task — you
don't need to create it yourself.

## Project Structure

```
todo_app/
├── todo.py       # main application logic (Task class + all functions)
├── tasks.json    # auto-created data file (persistence)
└── README.md     # this file
```

## Design Notes

- The `Task` class stores `title`, `description`, `category`, `completed`
  status, and a unique `task_id`.
- `save_tasks()` / `load_tasks()` handle all JSON file reading/writing.
- Input validation ensures titles/descriptions aren't left empty and that
  only a valid category or task ID is accepted.
- Every action gives clear, immediate feedback (✅ success / ❌ error messages).
