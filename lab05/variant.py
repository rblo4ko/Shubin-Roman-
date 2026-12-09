text = input("Введите текст: ")
words = text.split()
count = 0

for word in words:
    word = word.strip(".,!?;:").lower()

    if word == "":
        continue

    if word[0] in "аеёиоуыэюя":
        print(word)
        count += 1

if count == 0:
    print("Нет совпадений")

print("Количество:", count)