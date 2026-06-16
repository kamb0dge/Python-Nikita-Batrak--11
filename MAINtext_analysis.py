from text_analysis import TextStats


text = input(
    "Введіть текст: "
)

stats = TextStats(text)

print(
    "Кількість слів:",
    stats.count_words()
)

print(
    "Найчастіша літера:",
    stats.most_common_letter()
)