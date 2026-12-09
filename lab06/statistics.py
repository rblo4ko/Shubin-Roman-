numbers = []

for part in input("Введите целые числа: ").split():
    numbers.append(int(part))

if len(numbers) == 0:
    print("Нет данных")
else:
    print("Количество:", len(numbers))
    print("Сумма:", sum(numbers))
    print("Минимум:", min(numbers))
    print("Максимум:", max(numbers))
    print(f"Среднее: {sum(numbers) / len(numbers):.2f}")