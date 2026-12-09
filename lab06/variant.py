numbers = []

for part in input("Введите целые числа: ").split():
    numbers.append(int(part))

result = []

for number in numbers:
    if abs(number) % 10 == 2:
        result.append(number)

print("Выборка:", result)
print("Количество:", len(result))
print("Сумма:", sum(result))
print("Отсортированная копия:", sorted(result))