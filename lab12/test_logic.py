from copy import deepcopy

from logic import validate_records, add_record
from logic import find_records, set_completed
from logic import delete_record, statistics


# Проверка пустого списка

records = []

validate_records(records)

assert statistics(records) == {
    "total": 0,
    "completed": 0,
    "uncompleted": 0,
    "total_amount": 0,
    "categories": {}
}

assert find_records(records, "Закат") == []

print("Проверки пустого списка пройдены")


# Проверка добавления записей

first = add_record(records, "  Закат  ", "  Природа  ", 4)
second = add_record(records, "Фотосессия", "Портрет", 2)

assert first["id"] == 1
assert second["id"] == 2

assert first["title"] == "Закат"
assert first["category"] == "Природа"

assert first["completed"] is False

assert len(records) == 2

print("Проверки добавления пройдены")


# Проверка поиска

assert find_records(records, "ЗАК") == [first]
assert find_records(records, "зак") == [first]
assert find_records(records, "xyz") == []

try:
    find_records(records, "   ")
except ValueError:
    pass
else:
    assert False, "Пустой запрос не обнаружен"

print("Проверки поиска пройдены")


# Проверка изменения статуса

assert set_completed(records, 2, True) is True
assert second["completed"] is True

assert set_completed(records, 2, False) is True
assert second["completed"] is False

set_completed(records, 2, True)

original = deepcopy(records)

assert set_completed(records, 999, True) is False
assert records == original

print("Проверки изменения статуса пройдены")


# Проверка статистики

assert statistics(records) == {
    "total": 2,
    "completed": 1,
    "uncompleted": 1,
    "total_amount": 6,
    "categories": {
        "Природа": 4,
        "Портрет": 2
    }
}

assert records == original

print("Проверки статистики пройдены")


# Проверка удаления

assert delete_record(records, 999) is False
assert records == original

assert delete_record(records, 1) is True
assert len(records) == 1
assert records[0]["id"] == 2

third = add_record(records, "Горы", "Природа", 10)

assert third["id"] == 3

print("Проверки удаления пройдены")


# Проверка одинаковых названий

fourth = add_record(records, "Горы", "Природа", 5)

assert fourth["id"] == 4
assert len(find_records(records, "Горы")) == 2

print("Проверка одинаковых названий пройдена")


# Проверка структуры данных

def check_error(data):
    try:
        validate_records(data)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"


valid = {
    "id": 1,
    "title": "Закат",
    "category": "Природа",
    "amount": 4,
    "completed": False
}

validate_records([valid])

check_error({})
check_error([1])
check_error([valid, valid.copy()])

# Проверка неправильных значений

for field, value in [
    ("id", True),
    ("id", 0),
    ("id", "1"),
    ("title", ""),
    ("title", "   "),
    ("title", 123),
    ("category", ""),
    ("amount", -1),
    ("amount", True),
    ("amount", "4"),
    ("amount", 1.5),
    ("completed", "false"),
    ("completed", 0)
]:
    invalid = valid.copy()
    invalid[field] = value

    check_error([invalid])


# Проверка отсутствующих полей

for field in valid:
    invalid = valid.copy()
    del invalid[field]

    check_error([invalid])


# Проверка дополнительных полей

extended = valid.copy()
extended["description"] = "Дополнительная информация"

validate_records([extended])

print("Проверки структуры пройдены")
print("Все проверки логики пройдены")