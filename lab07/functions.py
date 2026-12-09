# Функция для вычисления суммы цифр числа
def sum_digits(number):
    number = abs(number)
    result = 0

    while number > 0:
        result += number % 10
        number //= 10

    return result


# Функция для вычисления среднего значения списка чисел
def average(numbers):
    if len(numbers) == 0:
        return None

    return sum(numbers) / len(numbers)


# Функция для нормализации текста
def normalize_text(text):
    return " ".join(text.lower().split())


# Функция для выбора чисел из списка, которые находятся в пределах порога
def select_numbers(numbers, threshold):
    result = []

    for number in numbers:
        if threshold < abs(number) < threshold * 2:
            result.append(number)

    return result


# Функция для проверки, является ли текст палиндромом
def is_palindrome(text):
    text = text.lower().replace(" ", "")

    if text == "":
        return False

    return text == text[::-1]