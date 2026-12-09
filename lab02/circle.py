import math

radius = float(input("Введите радиус круга: "))

# Расчет длины окружности
circumference = 2 * math.pi * radius

# Расчет площади круга
area = math.pi * radius ** 2

# Вывод результата
print("\n========== РАСЧЕТ КРУГА ==========")
print(f"Радиус: {radius}")
print(f"Число Пи: {math.pi}")
print("----------------------------------")
print(f"Длина окружности: {circumference:.2f}")
print(f"Площадь круга: {area:.2f}")
print("==================================")
