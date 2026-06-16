def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


try:
    n = int(input("Введіть n: "))

    if n < 0:
        raise ValueError

    print("Число Фібоначчі:", fibonacci(n))

except ValueError:
    print("Потрібно ввести невід'ємне ціле число.")