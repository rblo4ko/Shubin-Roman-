# Рекурсивная версия

def factorial(number):
    if number == 0:
        return 1

    return number * factorial(number - 1)


# Итеративная версия

def factorial_iterative(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


# Автоматические проверки

assert factorial(0) == 1
assert factorial(5) == 120

for number in range(21):
    assert factorial(number) == factorial_iterative(number)

    print(
        number,
        factorial(number),
        factorial_iterative(number)
    )

print("Все проверки факториала пройдены")