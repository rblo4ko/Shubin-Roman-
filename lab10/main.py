from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums


def read_positive_integer():
    while True:
        try:
            number = int(input("Введите положительное целое число: "))
        except ValueError:
            print("Не целое число")
            continue

        if number <= 0:
            print("Число должно быть больше нуля")
        else:
            return number


def main():
    print("Задание 1. Надёжный ввод размера")

    size = read_positive_integer()
    print("Введённый размер:", size)

    print("\nЗадание 2. Чтение таблицы и создание отчёта")

    folder = Path(__file__).resolve().parent

    source = folder / "matrix.txt"
    report = folder / "report.txt"

    try:
        matrix = read_matrix(source)

        rows = row_sums(matrix)
        columns = column_sums(matrix)
        result = selected_sum(matrix)

        rows_text = " ".join(map(str, rows))
        columns_text = " ".join(map(str, columns))

        report_text = (
            f"Суммы строк: {rows_text}\n"
            f"Суммы столбцов: {columns_text}\n"
            f"Результат варианта: {result}\n"
        )

        with open(report, "w", encoding="utf-8") as file:
            file.write(report_text)

        print("Исходная матрица:")

        for row in matrix:
            print(*row)

        print("\nСодержимое отчёта:")
        print(report_text)

        print("Отчёт успешно сохранён")

    except FileNotFoundError:
        print("Файл не найден")

    except UnicodeError:
        print("Ошибка кодировки файла")

    except ValueError as error:
        print("Ошибка формата:", error)

    except OSError as error:
        print("Ошибка файлового доступа:", error)


if __name__ == "__main__":
    main()