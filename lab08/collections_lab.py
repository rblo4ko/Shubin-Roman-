# Задание 1. Частоты слов

def word_counts(text):
    counts = {}

    for word in text.lower().split():
        word = word.strip(".,!?;:")

        if word == "":
            continue

        counts[word] = counts.get(word, 0) + 1

    return counts


def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


# Задание 2. Учебные интересы

def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


# Задание 3. Запись и пара

def record_example():
    record = {
        "title": "Python",
        "hours": 4
    }

    record["hours"] = 6
    record["completed"] = False

    pair = (record["title"], record["hours"])

    title, hours = pair

    print("Словарь:", record)
    print("Кортеж:", pair)
    print("Название:", title)
    print("Количество часов:", hours)


# Задание 4. Индивидуальный вариант 15

def totals_by_category(records):
    totals = {}

    for record in records:
        category = record["category"]
        amount = record["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


def titles_in_category(records, category):
    titles = []

    for record in records:
        if record["category"] == category:
            titles.append(record["title"])

    return titles


# Дополнительное задание

def sorted_totals(records):
    totals = totals_by_category(records)

    return sorted(
        totals.items(),
        key=lambda pair: (-pair[1], pair[0])
    )


# Основная программа

def main():
    print("Задание 1. Частоты слов")

    text = input("Введите текст: ")
    counts = word_counts(text)
    print_word_counts(counts)

    print("\nЗадание 2. Учебные интересы")

    first = input("Темы первого ученика: ").split()
    second = input("Темы второго ученика: ").split()

    print("Общие темы:", common_topics(first, second))
    print("Все темы:", all_topics(first, second))

    print("\nЗадание 3. Запись и пара")

    record_example()

    print("\nЗадание 4. Фотоколлекция")

    records = [
        {"title": "Закат", "category": "природа", "amount": 12},
        {"title": "Горы", "category": "природа", "amount": 25},
        {"title": "Улицы Москвы", "category": "город", "amount": 18},
        {"title": "Фотосессия", "category": "портрет", "amount": 30},
        {"title": "Архитектура", "category": "город", "amount": 15}
    ]

    totals = totals_by_category(records)

    print("Количество снимков по категориям:")

    for category in sorted(totals):
        print(f"{category}: {totals[category]}")

    category = input("Введите категорию: ")

    print("Результат поиска:", titles_in_category(records, category))


if __name__ == "__main__":
    main()