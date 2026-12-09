def validate_records(records):
    """Проверяет структуру записей. Не изменяет список."""

    if not isinstance(records, list):
        raise ValueError("Данные должны быть списком")

    ids = set()

    for i, record in enumerate(records, start=1):

        if not isinstance(record, dict):
            raise ValueError(f"Запись {i}: ожидался словарь")

        record_id = record.get("id")
        title = record.get("title")
        category = record.get("category")
        amount = record.get("amount")
        completed = record.get("completed")

        if type(record_id) is not int or record_id <= 0:
            raise ValueError(f"Запись {i}: неверный ID")

        if record_id in ids:
            raise ValueError(f"Запись {i}: повторяющийся ID")

        ids.add(record_id)

        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"Запись {i}: неверное название")

        if not isinstance(category, str) or not category.strip():
            raise ValueError(f"Запись {i}: неверная категория")

        if type(amount) is not int or amount < 0:
            raise ValueError(f"Запись {i}: неверное количество")

        if type(completed) is not bool:
            raise ValueError(f"Запись {i}: неверный статус")


def add_record(records, title, category, amount):
    """Добавляет запись в исходный список и возвращает её."""

    if records:
        new_id = max(record["id"] for record in records) + 1
    else:
        new_id = 1

    if not isinstance(title, str) or not isinstance(category, str):
        raise ValueError("Название и категория должны быть строками")

    record = {
        "id": new_id,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False
    }

    validate_records([record])

    records.append(record)

    return record


def find_records(records, query):
    """Возвращает найденные записи. Исходный список не меняет."""

    query = query.strip().lower()

    if not query:
        raise ValueError("Поисковый запрос не должен быть пустым")

    result = []

    for record in records:
        if query in record["title"].lower():
            result.append(record.copy())

    return result


def set_completed(records, record_id, completed):
    """Изменяет статус. Возвращает True при успехе, иначе False."""

    if type(completed) is not bool:
        raise ValueError("Статус должен быть логическим")

    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True

    return False


def delete_record(records, record_id):
    """Удаляет запись. Возвращает True при успехе, иначе False."""

    for i, record in enumerate(records):
        if record["id"] == record_id:
            records.pop(i)
            return True

    return False


def statistics(records):
    """Возвращает статистику, не изменяя исходные записи."""

    total = len(records)
    completed = 0
    total_amount = 0
    categories = {}

    for record in records:

        if record["completed"]:
            completed += 1

        amount = record["amount"]
        category = record["category"].strip()

        total_amount += amount

        categories[category] = categories.get(category, 0) + amount

    return {
        "total": total,
        "completed": completed,
        "uncompleted": total - completed,
        "total_amount": total_amount,
        "categories": categories
    }
    

def unfinished_records(records):
    result = []

    for record in records:
        if not record["completed"]:
            result.append(record.copy())

    return result