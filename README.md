# Task tracker (Python lab)

Простий трекер задач для одного дня. Список задач зберігається в JSON‑файлі.

Основні можливості:

- додавання нової задачі з описом;
- отримання всього списку задач;
- позначення задачі як виконаної.

Усі функції знаходяться в `src/logic.py`:

- `add_task(file_path, description)` – додає нову задачу;
- `complete_task(file_path, index)` – позначає задачу з індексом `index` як виконану;
- `list_tasks(file_path)` – повертає поточний список задач.

Приклад використання (інтерактивна консоль Python):

```python
from logic import add_task, complete_task, list_tasks

FILE = "tasks_2026-03-16.json"

add_task(FILE, "Підготувати звіт")
add_task(FILE, "Виконати лабораторну роботу")
complete_task(FILE, 0)

for task in list_tasks(FILE):
    print(task)
```

Тести знаходяться в каталозі `tests` і запускаються командою:

```bash
pytest
```

