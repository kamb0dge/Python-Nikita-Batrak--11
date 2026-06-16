def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


try:
    numbers = list(
        map(int, input(
            "Введіть числа через пробіл: "
        ).split())
    )

    print("Сума:", recursive_sum(numbers))

except ValueError:
    print("Потрібно вводити лише числа.")