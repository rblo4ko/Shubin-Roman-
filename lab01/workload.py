# Ввод данных по первому предмету
subject1 = input("Название первого предмета: ")
lessons1 = int(input("Количество занятий в неделю: "))
duration1 = int(input("Продолжительность занятия (мин): "))

# Ввод данных по второму предмету
subject2 = input("\nНазвание второго предмета: ")
lessons2 = int(input("Количество занятий в неделю: "))
duration2 = int(input("Продолжительность занятия (мин): "))

# Ввод доступного времени
available_hours = float(input("\nДоступное время на неделю (ч): "))

# Расчеты
time1 = lessons1 * duration1 # Общее время для первого предмета
time2 = lessons2 * duration2 # Общее время для второго предмета

total_minutes = time1 + time2 # Общее время в минутах
total_hours = total_minutes / 60 # Общее время в часах

free_hours = available_hours - total_hours # Свободное время
four_weeks = total_hours * 4 # Нагрузка за 4 недели

# Вывод результатов
print("\n========== УЧЕБНАЯ НАГРУЗКА ==========")
print(f"{subject1}: {time1} минут")
print(f"{subject2}: {time2} минут")
print("--------------------------------------")
print(f"Общая нагрузка: {total_minutes} минут")
print(f"Общая нагрузка: {total_hours:.2f} часов")
print(f"Свободное время: {free_hours:.2f} часов")
print(f"Нагрузка за 4 недели: {four_weeks:.2f} часов")
print("======================================")
