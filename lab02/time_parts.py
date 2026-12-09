# Ввод общего количества секунд
total_seconds = int(input("Введите количество секунд: "))

# Расчеты
hours = total_seconds // 3600 # Количество часов
remaining_seconds = total_seconds % 3600 # Количество оставшихся секунд после выделения часов

minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

# Вывод результата
print("\n========== ПЕРЕВОД ВРЕМЕНИ ==========")
print(f"Часы: {hours}")
print(f"Минуты: {minutes}")
print(f"Секунды: {seconds}")
print("-------------------------------------")
print(f"Результат: {hours} ч {minutes} мин {seconds} с")
print("=====================================")
