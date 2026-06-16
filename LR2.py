import sys
import os
from datetime import datetime


def get_file_info():
    if len(sys.argv) < 2:
        sys.stderr.write("Помилка: Не вказано шлях до файлу!\n")
        sys.stderr.write("Використання: python LR2.py <шлях_до_файлу>\n")
        sys.exit(1)

    file_path = sys.argv[1]

    if not os.path.exists(file_path):
        sys.stderr.write(f"Помилка: Файл за шляхом '{file_path}' не знайдено.\n")
        sys.exit(1)

    if not os.path.isfile(file_path):
        sys.stderr.write(f"Помилка: Об'єкт '{file_path}' є директорією, а не файлом.\n")
        sys.exit(1)

    file_name = os.path.basename(file_path)
    file_size_bytes = os.path.getsize(file_path)

    modification_time = os.path.getmtime(file_path)
    formatted_time = datetime.fromtimestamp(modification_time).strftime('%Y-%m-%d %H:%M:%S')

    sys.stdout.write(f"--- Інформація про файл ---\n")
    sys.stdout.write(f"Назва файлу: {file_name}\n")
    sys.stdout.write(f"Повний шлях: {os.path.abspath(file_path)}\n")
    sys.stdout.write(f"Розмір: {file_size_bytes} байт\n")
    sys.stdout.write(f"Дата останньої зміни: {formatted_time}\n")


if __name__ == "__LR2__":
    get_file_info()
