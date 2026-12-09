numbers = []

for part in input("Введите целые числа: ").split():
    numbers.append(int(part))

if len(numbers) == 0:
    print("Нет данных")
else:
    maximum = max(numbers)
    positions = []

    for i, number in enumerate(numbers):
        if number == maximum:
            positions.append(i)

    print("Позиции максимума:", positions)