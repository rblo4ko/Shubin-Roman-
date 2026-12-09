# Ввод информации
surname = input("Введите фамилию: ")
name = input("Введите имя: ")
group = input("Введите группу: ")
city = input("Введите город: ")
age = int(input("Введите возраст: "))
subject = input("Любимый предмет: ")
study_hours = float(input("Часов подготовки в неделю: "))

# Расчеты
future_age = age + 4
hours_four_weeks = study_hours * 4
hours_per_day = study_hours / 7

# Вывод информации
print("\n========== КАРТОЧКА СТУДЕНТА ==========")
print(f"ФИО: {name} {surname}")
print(f"Группа: {group}")
print(f"Город: {city}")
print(f"Возраст: {age} лет")
print(f"Возраст через 4 года: {future_age} лет")
print(f"Любимый предмет: {subject}")
print(f"Подготовка за неделю: {study_hours:.2f} ч.")
print(f"Подготовка за 4 недели: {hours_four_weeks:.2f} ч.")
print(f"Средняя подготовка в день: {hours_per_day:.2f} ч.")
print("=======================================")
