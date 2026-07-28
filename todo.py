import argparse
import json
import os

DATA_FILE = "tasks.json"

def load_tasks() -> list:
    """Load tasks from the JSON persistence file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks: list) -> None:
    """Save tasks to the JSON persistence file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(title: str) -> None:
    """Add a new task with a pending status."""
    tasks = load_tasks()
    task = {"id": len(tasks) + 1, "title": title, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: '{title}'")

def list_tasks() -> None:
    """List all stored tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- To-Do List ---")
    for t in tasks:
        status = "[x]" if t["completed"] else "[ ]"
        print(f"{t['id']}. {status} {t['title']}")
    print("-" * 18)

def complete_task(task_id: int) -> None:
    """Mark a task as completed by its ID."""
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["completed"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as completed.")
            return
    print(f"Task with ID {task_id} not found.")

def delete_task(task_id: int) -> None:
    """Delete a task by its ID and re-index remaining tasks."""
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"Task with ID {task_id} not found.")
        return
    # Re-index remaining tasks
    for index, t in enumerate(new_tasks, start=1):
        t["id"] = index
    save_tasks(new_tasks)
    print(f"Task {task_id} deleted successfully.")

def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser for the to-do app."""
    parser = argparse.ArgumentParser(description="Manage your to-do list")
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", nargs="+", help="Task title")

    subparsers.add_parser("list", help="List all tasks")

    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("task_id", type=int, help="Task ID to complete")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", type=int, help="Task ID to delete")

    return parser


def main(argv: list | None = None) -> None:
    """Main CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        add_task(" ".join(args.title))
    elif args.command == "list":
        list_tasks()
    elif args.command == "complete":
        complete_task(args.task_id)
    elif args.command == "delete":
        delete_task(args.task_id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()