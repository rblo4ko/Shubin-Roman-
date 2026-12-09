import csv
from pathlib import Path
from files_lab import read_matrix


def export_csv(matrix, path):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)


def main():
    folder = Path(__file__).resolve().parent

    source = folder / "matrix.txt"
    destination = folder / "matrix.csv"

    try:
        matrix = read_matrix(source)

        export_csv(matrix, destination)

        print("Таблица успешно экспортирована в CSV")

    except FileNotFoundError:
        print("Файл не найден")

    except UnicodeError:
        print("Ошибка кодировки")

    except ValueError as error:
        print("Ошибка формата:", error)

    except OSError as error:
        print("Ошибка файлового доступа:", error)


if __name__ == "__main__":
    main()