from collections_lab import word_counts
from collections_lab import common_topics, all_topics
from collections_lab import totals_by_category
from collections_lab import titles_in_category


# Задание 1. Частоты слов

assert word_counts("Python, python! SQL") == {
    "python": 2,
    "sql": 1
}

assert word_counts("!!!") == {}
assert word_counts("") == {}
assert word_counts("Мир мир МИР") == {"мир": 3}

print("Проверки задания 1 пройдены")


# Задание 2. Учебные интересы

first = ["python", "sql", "python"]
second = ["sql", "git"]

assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]

assert common_topics([], second) == []
assert all_topics([], second) == ["git", "sql"]

assert common_topics([], []) == []
assert all_topics([], []) == []

print("Проверки задания 2 пройдены")


# Контрольный набор записей

records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3}
]

original = [record.copy() for record in records]

assert totals_by_category(records) == {
    "основное": 7,
    "дополнительное": 2
}

assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}
assert titles_in_category([], "основное") == []

assert records == original

print("Проверки контрольного набора пройдены")


# Индивидуальный вариант 15

photos = [
    {"title": "Закат", "category": "природа", "amount": 12},
    {"title": "Горы", "category": "природа", "amount": 25},
    {"title": "Улицы Москвы", "category": "город", "amount": 18},
    {"title": "Фотосессия", "category": "портрет", "amount": 30},
    {"title": "Архитектура", "category": "город", "amount": 15}
]

original_photos = [record.copy() for record in photos]

assert totals_by_category(photos) == {
    "природа": 37,
    "город": 33,
    "портрет": 30
}

assert titles_in_category(photos, "природа") == ["Закат", "Горы"]
assert titles_in_category(photos, "город") == ["Улицы Москвы", "Архитектура"]
assert titles_in_category(photos, "портрет") == ["Фотосессия"]
assert titles_in_category(photos, "спорт") == []

assert photos == original_photos

# Проверки для доп задания

from collections_lab import sorted_totals

assert sorted_totals(photos) == [
    ("природа", 37),
    ("город", 33),
    ("портрет", 30)
]

assert sorted_totals([]) == []

equal_records = [
    {"title": "A", "category": "природа", "amount": 5},
    {"title": "B", "category": "город", "amount": 5}
]

assert sorted_totals(equal_records) == [
    ("город", 5),
    ("природа", 5)
]

print("Дополнительные проверки пройдены")

print("Проверки варианта 15 пройдены")
print("Все проверки пройдены")