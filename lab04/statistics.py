n = int(input("Введите количество чисел: "))

first = int(input("Введите число: "))

total = first # Сумма чисел
positive_count = 0 # Количество положительных чисел
maximum = first # Максимальное число

if first > 0:
    positive_count += 1

for i in range(1, n):
    number = int(input("Введите число: "))

    total += number

    if number > 0:
        positive_count += 1

    if number > maximum:
        maximum = number

print("Сумма:", total)
print("Количество положительных чисел:", positive_count)
print("Максимум:", maximum)