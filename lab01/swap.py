# Ввод названий аудиторий
first_room = input("Введите первую аудиторию: ")
second_room = input("Введите вторую аудиторию: ")

# Вывод исходных значений
print("\nДо обмена:")
print("Первая аудитория:", first_room)
print("Вторая аудитория:", second_room)

# Обмен значениями через временную переменную
temp = first_room
first_room = second_room
second_room = temp

# Вывод результатов
print("\nПосле обмена:")
print("Первая аудитория:", first_room)
print("Вторая аудитория:", second_room)
