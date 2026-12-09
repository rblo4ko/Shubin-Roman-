from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum


def check_error(path, content, expected_message=""):
    path.write_text(content, encoding="utf-8")

    try:
        read_matrix(path)
    except ValueError as error:
        assert expected_message in str(error)
    else:
        assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"

    # Проверка обычной матрицы

    path.write_text("1 2\n7 -1\n", encoding="utf-8")

    assert read_matrix(path) == [[7, -1]]

    print("Проверка чтения пройдена")

    # Проверка матрицы 1 на 1

    path.write_text("1 1\n0\n", encoding="utf-8")

    assert read_matrix(path) == [[0]]

    print("Проверка одного элемента пройдена")

    # Проверка контрольной матрицы

    path.write_text(
        "2 3\n1 -2 3\n4 0 -6\n",
        encoding="utf-8"
    )

    matrix = read_matrix(path)

    assert matrix == [[1, -2, 3], [4, 0, -6]]
    assert selected_sum(matrix) == 4

    print("Проверка контрольной матрицы пройдена")

    # Проверка ошибок формата

    check_error(path, "")
    check_error(path, "0 3\n")
    check_error(path, "1 2\n1\n", "Строка 2")
    check_error(path, "1 2\n1 x\n", "Строка 2")
    check_error(path, "1 1\n5\n6\n")
    check_error(path, "1 1\n5\n\n")
    check_error(path, "abc 3\n", "Строка 1")
    check_error(path, "2 1\n5\n")

    print("Проверки ошибок формата пройдены")

    # Проверка неправильной кодировки

    path.write_bytes(b"\xff\xfe\xff")

    try:
        read_matrix(path)
    except UnicodeError:
        pass
    else:
        assert False, "Ошибка кодировки не обнаружена"

    print("Проверка кодировки пройдена")

    # Проверка отсутствующего файла

    missing_path = Path(directory) / "missing.txt"

    try:
        read_matrix(missing_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Отсутствие файла не обнаружено"

    print("Проверка отсутствующего файла пройдена")


# Проверки индивидуального варианта 15

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 4
assert selected_sum([[7]]) == 7
assert selected_sum([[-5]]) == -5
assert selected_sum([[0]]) == 0
assert selected_sum([]) == 0

assert selected_sum([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]) == 25

assert selected_sum([[1, 2, 3, 4]]) == 4
assert selected_sum([[1], [2], [3]]) == 4

# Проверка сохранения исходной матрицы

matrix = [[1, -2, 3], [4, 0, -6]]
original = [row.copy() for row in matrix]

selected_sum(matrix)

assert matrix == original

print("Проверки варианта 15 пройдены")
print("Все проверки пройдены")