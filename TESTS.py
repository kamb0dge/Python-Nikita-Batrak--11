def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


def is_palindrome(text):
    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


def test_all():
    assert factorial(0) == 1
    assert factorial(5) == 120

    assert fibonacci(0) == 0
    assert fibonacci(7) == 13

    assert recursive_sum([1, 2, 3, 4]) == 10
    assert recursive_sum([]) == 0

    assert is_palindrome("level") is True
    assert is_palindrome("radar") is True
    assert is_palindrome("python") is False

    print("Усі тести успішно пройдено.")


test_all()