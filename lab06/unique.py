numbers = []

for part in input("Введите целые числа: ").split():
    numbers.append(int(part))

result = []

for number in numbers:
    if number not in result:
        result.append(number)

print("Исходный список:", numbers)
print("Список без повторов:", result)