import os
import json
import pytest
import todo

@pytest.fixture(autouse=True)
def clean_data_file():
    """Fixture to ensure a clean tasks.json file before and after each test."""
    if os.path.exists(todo.DATA_FILE):
        os.remove(todo.DATA_FILE)
    yield
    if os.path.exists(todo.DATA_FILE):
        os.remove(todo.DATA_FILE)

def test_load_empty_tasks():
    tasks = todo.load_tasks()
    assert tasks == []

def test_save_and_load_tasks():
    sample_tasks = [{"id": 1, "title": "Test Task", "completed": False}]
    todo.save_tasks(sample_tasks)
    loaded = todo.load_tasks()
    assert loaded == sample_tasks

def test_add_task():
    todo.add_task("Write unit tests")
    tasks = todo.load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Write unit tests"
    assert tasks[0]["completed"] is False
    assert tasks[0]["id"] == 1

def test_complete_task():
    todo.add_task("Finish capstone")
    todo.complete_task(1)
    tasks = todo.load_tasks()
    assert tasks[0]["completed"] is True

def test_delete_task():
    todo.add_task("Task 1")
    todo.add_task("Task 2")
    todo.delete_task(1)
    tasks = todo.load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Task 2"
    assert tasks[0]["id"] == 1  # Verify re-indexing


def test_main_accepts_multi_word_add_arguments(capsys):
    todo.main(["add", "Write", "tests"])
    captured = capsys.readouterr()
    assert "Task added" in captured.out
    tasks = todo.load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Write tests"