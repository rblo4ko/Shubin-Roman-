import json
from pathlib import Path

from logic import add_record, find_records, unfinished_records, unfinished_records
from logic import set_completed, delete_record, statistics, unfinished_records
from storage import load_records, save_records


def read_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Значение не должно быть пустым")


def read_integer(message, minimum=0):
    while True:
        try:
            number = int(input(message))
        except ValueError:
            print("Необходимо ввести целое число")
            continue

        if number < minimum:
            print(f"Число должно быть не меньше {minimum}")
        else:
            return number


def show_records(records):
    if not records:
        print("Нет записей")
        return

    for record in sorted(records, key=lambda item: item["id"]):

        if record["completed"]:
            status = "Обработано"
        else:
            status = "Не обработано"

        print(
            f"ID: {record['id']} | "
            f"{record['title']} | "
            f"{record['category']} | "
            f"{record['amount']} фото | "
            f"{status}"
        )


def show_statistics(records):
    result = statistics(records)

    print("\nСтатистика")
    print("Всего записей:", result["total"])
    print("Выполнено:", result["completed"])
    print("Не выполнено:", result["uncompleted"])
    print("Всего фотографий:", result["total_amount"])

    print("\nКоличество фотографий по категориям:")

    for category in sorted(result["categories"]):
        amount = result["categories"][category]
        print(f"{category}: {amount} фото")


def try_save(path, records):
    try:
        save_records(path, records)

    except (OSError, ValueError) as error:
        print("Ошибка сохранения:", error)
        return False

    print("Данные успешно сохранены")
    return True


def show_menu():
    print("\n===== ПЛАН ОБРАБОТКИ ФОТОГРАФИЙ =====")
    print("1. Показать записи")
    print("2. Добавить запись")
    print("3. Найти записи")
    print("4. Изменить статус")
    print("5. Удалить запись")
    print("6. Показать статистику")
    print("7. Сохранить данные")
    print("8. Выйти")
    print("9. Показать необработанные фотографии")


def main():
    folder = Path(__file__).resolve().parent
    path = folder / "data.json"

    # Загрузка данных

    try:
        records = load_records(path)
        print("Данные успешно загружены")

    except FileNotFoundError:
        records = []
        print("Файл отсутствует. Создан пустой список")

    except UnicodeError:
        print("Ошибка кодировки файла")
        return

    except json.JSONDecodeError as error:
        print("Повреждённый JSON:", error)
        return

    except ValueError as error:
        print("Ошибка структуры данных:", error)
        return

    except OSError as error:
        print("Ошибка файлового доступа:", error)
        return

    # Главное меню

    while True:
        show_menu()

        choice = input("Выберите действие: ").strip()

        # 1. Показать записи

        if choice == "1":
            show_records(records)

        # 2. Добавить запись

        elif choice == "2":
            title = read_text("Название фотосессии: ")
            category = read_text("Категория: ")

            amount = read_integer(
                "Количество фотографий: ", 0
            )

            record = add_record(
                records, title, category, amount
            )

            print("Запись добавлена. ID:", record["id"])

        # 3. Найти записи

        elif choice == "3":
            query = read_text("Введите название для поиска: ")

            result = find_records(records, query)

            if result:
                show_records(result)
            else:
                print("Ничего не найдено")

        # 4. Изменить статус

        elif choice == "4":
            record_id = read_integer("Введите ID: ", 1)

            if not any(r["id"] == record_id for r in records):
                print("Запись не найдена")
                continue

            while True:
                print("1. Обработано")
                print("2. Не обработано")

                status = input("Выберите статус: ").strip()

                if status == "1":
                    set_completed(records, record_id, True)
                    print("Статус изменён")
                    break

                elif status == "2":
                    set_completed(records, record_id, False)
                    print("Статус изменён")
                    break

                else:
                    print("Неверный статус")

        # 5. Удалить запись

        elif choice == "5":
            record_id = read_integer("Введите ID: ", 1)

            if not any(r["id"] == record_id for r in records):
                print("Запись не найдена")
                continue

            answer = input(
                "Подтвердите удаление (да/нет): "
            ).strip().lower()

            if answer == "да":
                delete_record(records, record_id)
                print("Запись удалена")
            else:
                print("Удаление отменено")

        # 6. Статистика

        elif choice == "6":
            show_statistics(records)

        # 7. Сохранение

        elif choice == "7":
            try_save(path, records)

        # 8. Выход

        elif choice == "8":
            while True:
                answer = input(
                    "Сохранить данные перед выходом (да/нет)? "
                ).strip().lower()

                if answer == "да":
                    if try_save(path, records):
                        print("Программа завершена")
                        return

                    break

                elif answer == "нет":
                    print("Выход без сохранения")
                    return

                else:
                    print("Введите да или нет")


        # 9. Показать необработанные фотографии
        
        elif choice == "9":
            show_records(unfinished_records(records))


        else:
            print("Неверная команда")


if __name__ == "__main__":
    main()