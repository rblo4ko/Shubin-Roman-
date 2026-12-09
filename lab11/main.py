import json
from pathlib import Path

from analysis import validate_todos
from analysis import completion_counts, top_users
from analysis import leader_tasks, select_tasks


def read_user_id():
    while True:
        try:
            user_id = int(input("Введите ID пользователя: "))
        except ValueError:
            print("Необходимо ввести целое число")
            continue

        if user_id <= 0:
            print("ID должен быть больше нуля")
        else:
            return user_id


def read_parameter():
    while True:
        parameter = input("Введите подстроку: ").strip()

        if parameter:
            return parameter

        print("Подстрока не должна быть пустой")


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    folder = Path(__file__).resolve().parent

    try:
        # Чтение исходных данных

        with open(folder / "todos.json", "r",
                  encoding="utf-8") as file:
            todos = json.load(file)

        # Проверка структуры

        validate_todos(todos)

        # Определение лидеров

        counts = completion_counts(todos)
        leaders = top_users(counts)
        completed = leader_tasks(todos, leaders)

        print("Количество завершённых задач:")

        for user_id in sorted(counts):
            print(f"Пользователь {user_id}: {counts[user_id]}")

        print("Лидеры:", leaders)

        # Индивидуальный вариант 15

        print("\nИндивидуальный вариант 15")

        user_id = read_user_id()
        parameter = read_parameter()

        selected = select_tasks(todos, user_id, parameter)

        print("Найденные задачи:")

        for todo in selected:
            print(f"{todo['id']}: {todo['title']}")

        print("Количество найденных задач:", len(selected))

        # Сохранение после проверки всех данных

        save_json(completed, folder / "leaders.json")
        save_json(selected, folder / "selected.json")

        print("Результаты успешно сохранены")

    except FileNotFoundError:
        print("Файл не найден")

    except UnicodeError:
        print("Ошибка кодировки файла")

    except json.JSONDecodeError as error:
        print("Ошибка синтаксиса JSON:", error)

    except ValueError as error:
        print("Ошибка структуры данных:", error)

    except OSError as error:
        print("Ошибка файлового доступа:", error)


if __name__ == "__main__":
    main()