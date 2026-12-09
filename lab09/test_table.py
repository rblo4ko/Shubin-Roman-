from table import row_sums, column_sums
from table import diagonal_pattern, transform


# Проверка прямоугольной матрицы

matrix = [[1, 2, 3], [4, 5, 6]]

assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]

print("Проверка прямоугольной матрицы пройдена")


# Проверка матрицы из одного элемента

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

print("Проверка одного элемента пройдена")


# Проверка матрицы с одним столбцом

matrix = [[1], [-1], [0]]

assert row_sums(matrix) == [1, -1, 0]
assert column_sums(matrix) == [0]

print("Проверка одного столбца пройдена")


# Проверка пустой матрицы

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

print("Проверка пустой матрицы пройдена")


# Проверка диагонального узора

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0]
]

print("Проверка диагонального узора пройдена")


# Проверка индивидуального варианта 15

matrix = [
    [-2, 0, 3],
    [4, -5, 6]
]

original = [row.copy() for row in matrix]

result = transform(matrix)

assert result == [
    [-1, 0, 1],
    [1, -1, 1]
]

assert transform([[0, 0]]) == [[0, 0]]
assert transform([[10, 20]]) == [[1, 1]]
assert transform([[-10, -20]]) == [[-1, -1]]

assert matrix == original

print("Проверки варианта 15 пройдены")


# Проверка независимости новой матрицы

result[0][0] = 100

assert matrix == original
assert matrix[0][0] == -2

print("Проверка независимости матрицы пройдена")


# Проверка независимости строк узора

pattern = diagonal_pattern(3)
pattern[0][0] = 100

assert pattern[1][0] == 2
assert pattern[2][0] == 2

print("Проверка независимости строк пройдена")

print("Все проверки пройдены")