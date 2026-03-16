# Task tracker (Python lab)

Простий трекер задач для одного дня. Список задач зберігається в JSON‑файлі.

Основні можливості:

- додавання нової задачі з описом;
- отримання всього списку задач;
- позначення задачі як виконаної;
- видалення задачі за індексом.

Усі функції знаходяться в `src/logic.py`:

- `add_task(file_path, description)` – додає нову задачу;
- `complete_task(file_path, index)` – позначає задачу з індексом `index` як виконану;
- `delete_task(file_path, index)` – видаляє задачу з індексом `index`;
- `list_tasks(file_path)` – повертає поточний список задач.

Приклад використання (інтерактивна консоль Python):

```python
from logic import add_task, complete_task, delete_task, list_tasks

FILE = "tasks_2026-03-16.json"

add_task(FILE, "Підготувати звіт")
add_task(FILE, "Виконати лабораторну роботу")
add_task(FILE, "Прибрати кімнату")
complete_task(FILE, 0)          # перша задача виконана
delete_task(FILE, 2)            # видаляємо третю задачу

for number, task in enumerate(list_tasks(FILE), start=1):
    status = "✓" if task["done"] else "✗"
    print(number, status, task["description"])
```

Тести знаходяться в каталозі `tests` і запускаються командою:

```bash
pytest
```

