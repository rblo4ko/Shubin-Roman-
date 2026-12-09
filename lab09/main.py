from table import row_sums, column_sums
from table import diagonal_pattern, transform


def main():
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))

    while rows <= 0 or columns <= 0:
        print("Размеры должны быть положительными")
        rows = int(input("Количество строк: "))
        columns = int(input("Количество столбцов: "))

    matrix = []

    for i in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]

        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]

        matrix.append(row)

    print("\nИсходная матрица:")

    for row in matrix:
        print(*row)

    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    size = int(input("\nВведите размер диагонального узора: "))

    while size <= 0:
        size = int(input("Введите положительный размер: "))

    print("Диагональный узор:")

    for row in diagonal_pattern(size):
        print(*row)

    print("\nИндивидуальный вариант 15")

    result = transform(matrix)

    print("Исходная матрица:")

    for row in matrix:
        print(*row)

    print("Преобразованная матрица:")

    for row in result:
        print(*row)


if __name__ == "__main__":
    main()