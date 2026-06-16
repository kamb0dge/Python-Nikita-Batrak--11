def letter_statistics(text):
    statistics = {}

    for char in text:
        if char.isalpha():
            char = char.lower()

            if char in statistics:
                statistics[char] += 1
            else:
                statistics[char] = 1

    return statistics


text = input("Введіть текст: ")

result = letter_statistics(text)

print("Статистика літер:")

for letter, count in sorted(result.items()):
    print(f"{letter}: {count}")