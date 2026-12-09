import json
from pathlib import Path
from tempfile import TemporaryDirectory
from copy import deepcopy

from analysis import validate_todos
from analysis import completion_counts, top_users
from analysis import leader_tasks, select_tasks
from main import save_json


# Исходный набор

folder = Path(__file__).resolve().parent

with open(folder / "todos.json", "r",
          encoding="utf-8") as file:
    todos = json.load(file)

original = deepcopy(todos)


# Проверка структуры

validate_todos(todos)

print("Проверка структуры пройдена")


# Проверка количества задач и лидеров

counts = completion_counts(todos)

assert counts == {5: 2, 10: 2}

leaders = top_users(counts)

assert leaders == [5, 10]

completed = leader_tasks(todos, leaders)

assert [todo["id"] for todo in completed] == [1, 3, 4, 5]

print("Проверки учебного набора пройдены")


# Проверка пустого набора

assert completion_counts([]) == {}
assert top_users({}) == []
assert leader_tasks([], []) == []

print("Проверки пустого набора пройдены")


# Проверка незавершённых задач

unfinished = [
    {
        "id": 1,
        "userId": 5,
        "title": "Задача",
        "completed": False
    }
]

assert completion_counts(unfinished) == {5: 0}
assert top_users(completion_counts(unfinished)) == []
assert leader_tasks(unfinished, []) == []

print("Проверки незавершённых задач пройдены")


# Проверка лидеров

assert top_users({5: 3, 10: 1}) == [5]
assert top_users({10: 2, 5: 2}) == [5, 10]
assert top_users({5: 0, 10: 0}) == []

print("Проверки лидеров пройдены")


# Индивидуальный вариант 15

selected = select_tasks(todos, 5, "и")

assert [todo["id"] for todo in selected] == [5]

assert select_tasks(todos, 999, "и") == []
assert select_tasks(todos, 5, "xyz") == []

assert select_tasks(todos, 5, "И") == selected
assert select_tasks(todos, 5, "  и  ") == selected

assert select_tasks(todos, 5, "СписКИ") == selected

# Незавершённая задача не должна попадать в результат

assert select_tasks(todos, 5, "Циклы") == []

assert select_tasks([], 5, "и") == []

print("Проверки варианта 15 пройдены")


# Функция проверки ожидаемых ошибок

def check_error(data):
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"


# Вместо списка передан словарь

check_error({"id": 1})


# Повторяющийся ID

invalid = deepcopy(todos)
invalid[1]["id"] = invalid[0]["id"]

check_error(invalid)


# Отсутствующий userId

invalid = deepcopy(todos)
del invalid[0]["userId"]

check_error(invalid)


# Строка вместо логического значения

invalid = deepcopy(todos)
invalid[0]["completed"] = "false"

check_error(invalid)


# Логическое значение вместо ID

invalid = deepcopy(todos)
invalid[0]["id"] = True

check_error(invalid)


# Пустое название

invalid = deepcopy(todos)
invalid[0]["title"] = ""

check_error(invalid)


# Неположительный ID

invalid = deepcopy(todos)
invalid[0]["id"] = 0

check_error(invalid)

print("Проверки ошибок структуры пройдены")


# Проверка записи и повторного чтения JSON

with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"

    save_json(selected, path)

    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)

    assert restored == selected

    path = Path(directory) / "leaders.json"

    save_json(completed, path)

    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)

    assert restored == completed

print("Проверки сохранения JSON пройдены")


# Проверка сохранения исходных данных

assert todos == original

print("Проверка сохранности данных пройдена")
print("Все проверки пройдены")