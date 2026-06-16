def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


try:
    n = int(input("Введіть число: "))

    if n < 0:
        raise ValueError

    print("Факторіал:", factorial(n))

except ValueError:
    print("Потрібно ввести невід'ємне ціле число.")