text = input("Введите текст: ")
text = text.lower().replace(" ", "")

i = 0
palindrome = True

while i < len(text) // 2:
    if text[i] != text[-i - 1]:
        palindrome = False
        break

    i += 1

if text == "":
    print("Нет текста")
elif palindrome:
    print("Палиндром")
else:
    print("Не палиндром")