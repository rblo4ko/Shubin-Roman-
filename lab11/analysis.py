# Проверка структуры данных

def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    ids = set()

    for i, todo in enumerate(data, start=1):
        if not isinstance(todo, dict):
            raise ValueError(f"Запись {i}: ожидался словарь")

        task_id = todo.get("id")
        user_id = todo.get("userId")
        title = todo.get("title")
        completed = todo.get("completed")

        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"Запись {i}: неверный id")

        if task_id in ids:
            raise ValueError(f"Запись {i}: повторяющийся id")

        ids.add(task_id)

        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Запись {i}: неверный userId")

        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"Запись {i}: неверное название")

        if type(completed) is not bool:
            raise ValueError(f"Запись {i}: неверное поле completed")


# Подсчёт завершённых задач

def completion_counts(todos):
    counts = {}

    for todo in todos:
        user_id = todo["userId"]

        if user_id not in counts:
            counts[user_id] = 0

        if todo["completed"]:
            counts[user_id] += 1

    return counts


# Определение лидеров

def top_users(counts):
    if not counts:
        return []

    maximum = max(counts.values())

    if maximum == 0:
        return []

    leaders = []

    for user_id in counts:
        if counts[user_id] == maximum:
            leaders.append(user_id)

    return sorted(leaders)


# Завершённые задачи лидеров

def leader_tasks(todos, leaders):
    result = []

    for todo in todos:
        if todo["userId"] in leaders and todo["completed"]:
            result.append(todo.copy())

    return result


# Индивидуальный вариант 15

def select_tasks(todos, user_id, parameter=None):
    if not isinstance(parameter, str) or not parameter.strip():
        raise ValueError("Подстрока не должна быть пустой")

    parameter = parameter.strip().lower()

    result = []

    for todo in todos:
        if todo["userId"] == user_id:
            if todo["completed"]:
                if parameter in todo["title"].lower():
                    result.append(todo.copy())

    return result