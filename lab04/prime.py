n = int(input("Введите целое число (не меньше 2): "))

divisor = 2

while divisor * divisor <= n and n % divisor != 0:
    divisor += 1

if divisor * divisor > n:
    print("Простое число")
else:
    print("Составное число")