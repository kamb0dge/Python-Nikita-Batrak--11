import time


def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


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


n = int(input("Введіть n: "))

start = time.time()
result1 = fibonacci(n)
normal_time = time.time() - start

start = time.time()
result2 = fibonacci_memo(n)
optimized_time = time.time() - start

speedup = (
    (normal_time - optimized_time)
    / normal_time
) * 100

print("\nЗвичайна рекурсія:")
print("Результат:", result1)
print("Час:", normal_time)

print("\nМемоізація:")
print("Результат:", result2)
print("Час:", optimized_time)

print(
    f"\nПришвидшення: {speedup:.2f}%"
)