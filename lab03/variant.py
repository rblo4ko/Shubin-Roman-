value = int(input("Введите процент заполнения архива (0–100): "))

if value < 0 or value > 100:
    print("Ошибка диапазона")
elif value <= 44:
    print("Есть место")
elif value <= 94:
    print("Архив растёт")
else:
    print("Почти заполнен")
