# Ввод информации о заказе
order_name = "Туристический магазин"
customer = input("Введите имя заказчика: ")

# Первая позиция — фонарики
print("\nПервая позиция — Фонарики")
product1 = "Фонарики"
quantity1 = int(input("Количество фонариков: "))
price1 = float(input("Цена одного фонарика (руб.): "))

# Вторая позиция — компасы
print("\nВторая позиция — Компасы")
product2 = "Комапсы"
quantity2 = int(input("Количество компасов: "))
price2 = float(input("Цена одного компаса (руб.): "))

# Ввод стоимости доставки, скидки и оплаты
delivery = float(input("\nСтоимость доставки (руб.): "))
discount_percent = float(input("Размер скидки (от 0 до 100%): "))
payment = float(input("Внесенная сумма (руб.): "))

# Расчеты стоимости товаров
cost1 = quantity1 * price1 # Общая стоимость фонариков
cost2 = quantity2 * price2 # Общая стоимость компасов

products_total = cost1 + cost2 # Расчет общей стоимости товаров

# Расчет скидки только на товары
discount = products_total * discount_percent / 100

# Расчет итоговой суммы с учетом доставки
total = products_total - discount + delivery

# Расчет общего количества товаров и сдачи
total_quantity = quantity1 + quantity2
change = payment - total

# Вывод информации о заказе
print("\n========== ТУРИСТИЧЕСКИЙ МАГАЗИН ==========")
print(f"Заказчик: {customer}")
print("--------------------------------------------")
print("Название | Количество | Цена | Стоимость")
print("--------------------------------------------")

print(f"{product1} | {quantity1} | {price1:.2f} | {cost1:.2f}")
print(f"{product2} | {quantity2} | {price2:.2f} | {cost2:.2f}")

print("--------------------------------------------")
print(f"Стоимость товаров: {products_total:.2f} руб.")
print(f"Размер скидки: {discount:.2f} руб.")
print(f"Скидка: {discount_percent:.2f}%")
print(f"Доставка: {delivery:.2f} руб.")
print(f"Итоговая сумма: {total:.2f} руб.")
print(f"Общее количество единиц: {total_quantity}")
print(f"Внесено: {payment:.2f} руб.")
print(f"Сдача: {change:.2f} руб.")
print("============================================")
