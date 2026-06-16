import threading
import time
import random

def download_file(file_name):
    print(f"Почалося завантаження {file_name}...")
    duration = random.randint(3, 5)
    time.sleep(duration)
    print(f"--- {file_name} успішно завантажено за {duration} сек! ---")

threads = []
for i in range(1, 4):
    t = threading.Thread(target=download_file, args=(f"Файл_{i}.zip",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Усі завантаження завершено.")
