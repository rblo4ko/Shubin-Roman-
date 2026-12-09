# Фрагмент А: сложение чисел вместо соединения строк

print("Фрагмент А")

first = "2"
second = "3"

print("Тип первого значения до преобразования:", type(first))
print("Тип второго значения до преобразования:", type(second))

first = int(first)
second = int(second)

print("Тип первого значения после преобразования:", type(first))
print("Тип второго значения после преобразования:", type(second))

result = first + second
print("Сумма чисел:", result)




# Фрагмент Б: расчет возраста через год

print("\nФрагмент Б")

age = input("Введите возраст: ")

print("Тип возраста до преобразования:", type(age))

age = int(age)

print("Тип возраста после преобразования:", type(age))

future_age = age + 1
print("Возраст через год:", future_age)




# Фрагмент В: правильный расчет среднего арифметического

print("\nФрагмент В")

first = 4
second = 7
third = 10

average = (first + second + third) / 3

print("Среднее арифметическое:", average)
