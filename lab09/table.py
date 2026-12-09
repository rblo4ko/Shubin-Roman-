# Задание 1. Суммы строк

def row_sums(matrix):
    result = []

    for row in matrix:
        result.append(sum(row))

    return result


# Задание 2. Суммы столбцов

def column_sums(matrix):
    if len(matrix) == 0:
        return []

    result = []

    for column in range(len(matrix[0])):
        total = 0

        for row in range(len(matrix)):
            total += matrix[row][column]

        result.append(total)

    return result


# Задание 3. Диагональный узор

def diagonal_pattern(size):
    matrix = []

    for row in range(size):
        new_row = []

        for column in range(size):
            if row == column:
                new_row.append(0)
            elif row < column:
                new_row.append(1)
            elif row > column:
                new_row.append(2)

        matrix.append(new_row)

    return matrix


# Задание 4. Индивидуальный вариант 15

def transform(matrix):
    result = []

    for row in matrix:
        new_row = []

        for number in row:
            if number > 0:
                new_row.append(1)
            elif number < 0:
                new_row.append(-1)
            else:
                new_row.append(0)

        result.append(new_row)

    return result