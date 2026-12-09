from functions import sum_digits, average
from functions import normalize_text, select_numbers


def main():
    number = int(input("Введите целое число: "))
    print("Сумма цифр:", sum_digits(number))

    numbers = []

    for part in input("Введите числа через пробел: ").split():
        numbers.append(int(part))

    result = average(numbers)

    if result is None:
        print("Нет данных")
    else:
        print("Среднее:", result)

    text = input("Введите текст: ")
    print("Нормализованный текст:", normalize_text(text))

    threshold = int(input("Введите порог: "))

    if threshold < 0:
        print("Порог должен быть неотрицательным")
    else:
        print("Выбранные числа:", select_numbers(numbers, threshold))


if __name__ == "__main__":
    main()