def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    if len(lines) == 0:
        raise ValueError("Файл пуст")

    header = lines[0].split()

    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа")

    try:
        rows, columns = map(int, header)
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть положительными")

    if len(lines) - 1 != rows:
        raise ValueError(f"Ожидалось {rows} строк данных, получено {len(lines) - 1}")

    matrix = []

    for i in range(rows):
        parts = lines[i + 1].split()

        if len(parts) != columns:
            raise ValueError(f"Строка {i + 2}: ожидалось {columns} чисел")

        try:
            row = [int(part) for part in parts]
        except ValueError:
            raise ValueError(f"Строка {i + 2}: обнаружено нецелое число")

        matrix.append(row)

    return matrix


# Индивидуальный вариант 15

def selected_sum(matrix):
    total = 0

    for i, row in enumerate(matrix):
        for j, number in enumerate(row):
            if (i + j) % 2 == 0:
                total += number

    return total