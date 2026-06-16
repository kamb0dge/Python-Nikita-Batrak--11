cache = {}


def fibonacci_memo(n):
    if n in cache:
        return cache[n]

    if n <= 1:
        return n

    cache[n] = (
        fibonacci_memo(n - 1)
        + fibonacci_memo(n - 2)
    )

    return cache[n]


factorial_cache = {}


def factorial_memo(n):
    if n in factorial_cache:
        return factorial_cache[n]

    if n == 0 or n == 1:
        return 1

    factorial_cache[n] = (
        n * factorial_memo(n - 1)
    )

    return factorial_cache[n]


def test_all():
    assert fibonacci_memo(0) == 0
    assert fibonacci_memo(1) == 1
    assert fibonacci_memo(10) == 55
    assert fibonacci_memo(20) == 6765

    assert factorial_memo(0) == 1
    assert factorial_memo(5) == 120
    assert factorial_memo(10) == 3628800

    print("Усі тести успішно пройдено.")


test_all()