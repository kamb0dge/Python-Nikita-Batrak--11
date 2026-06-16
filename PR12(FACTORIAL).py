import time


def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


cache = {}


def factorial_memo(n):
    if n in cache:
        return cache[n]

    if n == 0 or n == 1:
        return 1

    cache[n] = n * factorial_memo(n - 1)

    return cache[n]


n = int(input("Введіть число: "))

start = time.time()
result1 = factorial(n)
normal_time = time.time() - start

start = time.time()
result2 = factorial_memo(n)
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