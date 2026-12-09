from functions import sum_digits, average
from functions import normalize_text, select_numbers

from functions import is_palindrome

# Проверка палиндрома
assert is_palindrome("А роза упала на лапу Азора") == True
assert is_palindrome("топот") == True
assert is_palindrome("а    ") == True
assert is_palindrome("Python") == False
assert is_palindrome("А!") == False
assert is_palindrome("   ") == False
assert is_palindrome("") == False

print("Проверки палиндрома пройдены")

# Проверка суммы цифр
assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert sum_digits(12345) == 15

# Проверка среднего значения
assert average([]) is None
assert average([2, 4, 6]) == 4
assert average([8]) == 8
assert abs(average([1, 2]) - 1.5) < 1e-9

# Проверка нормализации текста
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
assert normalize_text("") == ""
assert normalize_text("PYTHON") == "python"

print("Базовые проверки пройдены")


# Проверка индивидуального варианта
assert select_numbers([-5, 0, 2, 5], 2) == []
assert select_numbers([], 2) == []

# Проверка границ
assert select_numbers([-6, -5, -4, -3, 3, 4, 5, 6], 3) == [-5, -4, 4, 5]

# Проверка нулевого порога
assert select_numbers([-2, -1, 0, 1, 2], 0) == []

# Проверка повторов
assert select_numbers([4, 4, -4, 5, 5], 3) == [4, 4, -4, 5, 5]

# Проверка сохранения исходного списка
numbers = [6, 4, -5, 4, 3]
original = numbers.copy()

assert select_numbers(numbers, 3) == [4, -5, 4]
assert numbers == original

print("Проверки варианта 15 пройдены")
print("Все проверки пройдены")