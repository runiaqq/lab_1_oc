import json
import os
from typing import Dict, List


Task = Dict[str, object]


def load_tasks(file_path: str) -> List[Task]:
    """Return list of tasks stored in JSON file.

    If the file does not exist or is empty/invalid, an empty list is returned.
    """
    if not os.path.exists(file_path):
        return []

    with open(file_path, encoding="utf-8") as source:
        try:
            data = json.load(source)
        except json.JSONDecodeError:
            return []

    if isinstance(data, list):
        return data
    return []


def save_tasks(file_path: str, tasks: List[Task]) -> None:
    """Save list of tasks to JSON file."""
    with open(file_path, "w", encoding="utf-8") as target:
        json.dump(tasks, target, ensure_ascii=False, indent=2)


def add_task(file_path: str, description: str) -> List[Task]:
    """Add new task with given description.

    The task is marked as not completed.
    """
    description = description.strip()
    if not description:
        raise ValueError("Task description must not be empty")

    tasks = load_tasks(file_path)
    tasks.append({"description": description, "done": False})
    save_tasks(file_path, tasks)
    return tasks


def complete_task(file_path: str, index: int) -> List[Task]:
    """Mark task with given index as completed."""
    tasks = load_tasks(file_path)
    if index < 0 or index >= len(tasks):
        raise IndexError("Task index is out of range")

    tasks[index]["done"] = True
    save_tasks(file_path, tasks)
    return tasks


def delete_task(file_path: str, index: int) -> List[Task]:
    """Remove task with given index from the list."""
    tasks = load_tasks(file_path)
    if index < 0 or index >= len(tasks):
        raise IndexError("Task index is out of range")

    del tasks[index]
    save_tasks(file_path, tasks)
    return tasks


def list_tasks(file_path: str) -> List[Task]:
    """Return current list of tasks."""
    return load_tasks(file_path)
