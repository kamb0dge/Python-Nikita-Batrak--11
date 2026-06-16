import sys
import os
from datetime import datetime


def process_single_file(file_path):
    """Функція для обробки та виведення інформації про один файл."""
    if not os.path.exists(file_path):
        sys.stderr.write(f"Помилка: Файл за шляхом '{file_path}' не знайдено.\n")
        return False

    if not os.path.isfile(file_path):
        sys.stderr.write(f"Помилка: Об'єкт '{file_path}' є директорією, а не файлом.\n")
        return False

    file_name = os.path.basename(file_path)
    file_size_bytes = os.path.getsize(file_path)
    modification_time = os.path.getmtime(file_path)
    formatted_time = datetime.fromtimestamp(modification_time).strftime('%Y-%m-%d %H:%M:%S')

    sys.stdout.write(f"--- Інформація про файл: {file_name} ---\n")
    sys.stdout.write(f"Повний шлях: {os.path.abspath(file_path)}\n")
    sys.stdout.write(f"Розмір: {file_size_bytes} байт\n")
    sys.stdout.write(f"Дата останньої зміни: {formatted_time}\n\n")
    return True


def main():
    raw_paths = ""

    if len(sys.argv) >= 2:
        raw_paths = sys.argv[1]
    else:
        raw_paths = os.environ.get("FILE_PATH", "")

    if not raw_paths:
        sys.stderr.write("Помилка: Шлях до файлу не заданий ні в args, ні в змінній середовища FILE_PATH!\n")
        sys.exit(1)

    files_list = raw_paths.split(":")

    for path in files_list:
        clean_path = path.strip()
        if clean_path:
            process_single_file(clean_path)


if __name__ == "__main__":
    main()
