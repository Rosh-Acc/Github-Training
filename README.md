# CLI To-Do Application

A simple and practical command-line to-do list application built in Python. It allows you to add, view, complete, and delete tasks from your terminal, with data persisted in a JSON file for convenience.

## Overview

This project demonstrates a clean Python CLI implementation using the built-in argparse module. The application stores tasks locally in a JSON file, making it easy to manage your to-do list without needing a database or external service.

### Features

- Add new tasks with a title
- List all saved tasks with their completion status
- Mark tasks as completed
- Delete tasks and automatically re-index remaining entries
- Persistent storage using JSON
- Built-in help and argument parsing with argparse

## Installation

1. Ensure you have Python 3.8+ installed.
2. Open a terminal and navigate to the project directory:

```bash
cd todo_cli
```

3. Optionally, install pytest if you want to run the test suite:

```bash
python -m pip install pytest
```

## Usage

Run the application with Python:

```bash
python todo.py --help
```

### Add a task

```bash
python todo.py add "Write documentation"
```

### List all tasks

```bash
python todo.py list
```

### Complete a task

```bash
python todo.py complete 1
```

### Delete a task

```bash
python todo.py delete 1
```

## Running Tests

The project includes a pytest test suite. From the project directory, run:

```bash
python -m pytest -q
```

This will execute all available tests and confirm the application behavior remains correct.

## Project Structure

```text
todo_cli/
├── README.md
├── todo.py
├── test_todo.py
└── tasks.json   # Generated automatically when the app is used
```

### File Descriptions

- todo.py: Contains the CLI logic, task persistence, and command handlers.
- test_todo.py: Contains unit tests for loading, saving, adding, completing, and deleting tasks.
- README.md: Project documentation and usage instructions.
- tasks.json: JSON file created at runtime to store tasks.

## Example Workflow

```bash
python todo.py add "Buy groceries"
python todo.py add "Finish homework"
python todo.py list
python todo.py complete 1
python todo.py delete 2
```

## Notes

- Task IDs are assigned automatically when a task is created.
- Completed tasks are marked with a checked status in the list output.
- The application will create a tasks.json file the first time you save a task.
