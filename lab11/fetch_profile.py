import json
import socket

from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def validate_profile(data):
    if not isinstance(data, dict):
        raise ValueError("Ожидался словарь")

    if not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")


# Получение профиля через интернет

def fetch_profile(login):
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")

    url = "https://api.github.com/users/" + quote(
        login.strip(), safe=""
    )

    request = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-course-lab11"
    })

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    validate_profile(data)

    return data


# Чтение локального профиля

def load_profile(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    validate_profile(data)

    return data


# Общая функция вывода профиля

def print_profile(data):
    print("Логин:", data["login"])
    print("ID:", data.get("id"))
    print("Имя:", data.get("name"))


def main():
    folder = Path(__file__).resolve().parent

    print("Выберите источник профиля:")
    print("1. Получить через интернет")
    print("2. Использовать локальный пример")

    choice = input("Ваш выбор: ")

    try:
        if choice == "1":
            login = input("Логин GitHub: ")
            data = fetch_profile(login)

        elif choice == "2":
            data = load_profile(folder / "profile_sample.json")
            print("Использованы учебные локальные данные")

        else:
            print("Неверный пункт меню")
            return

        print_profile(data)

        output = folder / "profile.json"

        with open(output, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

        print("Профиль успешно сохранён")

    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")

    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")

    except UnicodeError:
        print("Ошибка кодировки")

    except json.JSONDecodeError as error:
        print("Ошибка синтаксиса JSON:", error)

    except ValueError as error:
        print("Ошибка данных:", error)

    except OSError as error:
        print("Ошибка доступа:", error)


if __name__ == "__main__":
    main()