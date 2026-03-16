from pathlib import Path

import pytest

from logic import add_task, complete_task, delete_task, list_tasks


def test_add_task_creates_file_and_adds_task(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"

    tasks = add_task(str(file_path), "Do homework")

    assert file_path.exists()
    assert len(tasks) == 1
    assert tasks[0]["description"] == "Do homework"
    assert tasks[0]["done"] is False


def test_list_tasks_returns_saved_tasks(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"
    add_task(str(file_path), "Task 1")
    add_task(str(file_path), "Task 2")

    tasks = list_tasks(str(file_path))

    descriptions = [task["description"] for task in tasks]
    assert descriptions == ["Task 1", "Task 2"]


def test_complete_task_marks_task_as_done(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"
    add_task(str(file_path), "Read book")

    tasks = complete_task(str(file_path), 0)

    assert tasks[0]["done"] is True


def test_complete_task_invalid_index_raises(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"
    add_task(str(file_path), "Task only")

    with pytest.raises(IndexError):
        complete_task(str(file_path), 1)


def test_add_task_rejects_empty_description(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"

    with pytest.raises(ValueError):
        add_task(str(file_path), "   ")


def test_delete_task_removes_task(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"
    add_task(str(file_path), "First")
    add_task(str(file_path), "Second")

    tasks_after_delete = delete_task(str(file_path), 0)

    assert len(tasks_after_delete) == 1
    assert tasks_after_delete[0]["description"] == "Second"


def test_delete_task_invalid_index_raises(tmp_path: Path) -> None:
    file_path = tmp_path / "tasks.json"
    add_task(str(file_path), "Only")

    with pytest.raises(IndexError):
        delete_task(str(file_path), 1)
