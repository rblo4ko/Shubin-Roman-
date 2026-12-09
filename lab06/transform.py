numbers = []

for part in input("Введите целые числа: ").split():
    numbers.append(int(part))

new_numbers = []

for number in numbers:
    new_numbers.append(abs(number))

print("Исходный список:", numbers)
print("Новый список:", new_numbers)