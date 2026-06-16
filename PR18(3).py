import threading
import random

numbers = [random.randint(1, 100) for _ in range(1000)]

partial_sums = [0] * 4


def sum_part(sublist, index):
    partial_sums[index] = sum(sublist)
    print(f"Потік {index + 1} обчислив суму частини: {partial_sums[index]}")


threads = []
chunk_size = 250

for i in range(4):
    start = i * chunk_size
    end = start + chunk_size
    sublist = numbers[start:end]

    t = threading.Thread(target=sum_part, args=(sublist, i))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

total_sum = sum(partial_sums)
print(f"\nРеальна сума всього списку (перевірка): {sum(numbers)}")
print(f"Загальна сума, обчислена через потоки: {total_sum}")
