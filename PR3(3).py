numbers_str = input("Введіть числа через кому: ")

numbers_list = numbers_str.split(",")

numbers = [int(num.strip()) for num in numbers_list]

total = sum(numbers)

average = total / len(numbers)

print("Сума:", total)
print("Середнє значення:", average)