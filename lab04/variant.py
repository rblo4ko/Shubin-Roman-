n = int(input("Введите количество чисел: "))

count = 0
total = 0

for i in range(n):
    number = int(input("Введите число: "))

    if abs(number) % 10 == 2:
        count += 1
        total += number

print("Количество подходящих чисел:", count)
print("Сумма подходящих чисел:", total)