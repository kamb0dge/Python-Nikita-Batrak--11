import os
import sys
import logging
from datetime import datetime

log_file_path = os.environ.get("SNIPPETS_LOG_PATH", "app.log")
log_level_str = os.environ.get("SNIPPETS_LOG_LEVEL", "INFO").upper()

numeric_level = getattr(logging, log_level_str, logging.INFO)

logging.basicConfig(
    filename=log_file_path,
    level=numeric_level,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


def process_single_file(file_path):
    logging.info(f"Початок перевірки об'єкта: '{file_path}'")

    if not os.path.exists(file_path):
        error_msg = f"Файл за шляхом '{file_path}' не знайдено."
        logging.error(error_msg)
        sys.stderr.write(f"Помилка: {error_msg}\n")
        return False

    if not os.path.isfile(file_path):
        warning_msg = f"Об'єкт '{file_path}' є директорією, а не файлом."
        logging.warning(warning_msg)
        sys.stderr.write(f"Помилка: {warning_msg}\n")
        return False

    file_name = os.path.basename(file_path)
    file_size_bytes = os.path.getsize(file_path)
    modification_time = os.path.getmtime(file_path)
    formatted_time = datetime.fromtimestamp(modification_time).strftime('%Y-%m-%d %H:%M:%S')

    logging.info(f"Успішно оброблено файл: {file_name} ({file_size_bytes} байт)")

    sys.stdout.write(f"--- Інформація про файл: {file_name} ---\n")
    sys.stdout.write(f"Повний шлях: {os.path.abspath(file_path)}\n")
    sys.stdout.write(f"Розмір: {file_size_bytes} байт\n")
    sys.stdout.write(f"Дата останньої зміни: {formatted_time}\n\n")
    return True


def main():
    logging.info("Програму запущено.")
    raw_paths = ""

    if len(sys.argv) >= 2:
        raw_paths = sys.argv
        logging.info("Шляхи до файлів отримано з аргументів командного рядка (args).")
    else:
        raw_paths = os.environ.get("FILE_PATH", "")
        if raw_paths:
            logging.info("Шляхи до файлів отримано зі змінної середовища FILE_PATH.")

    if not raw_paths:
        error_msg = "Шлях до файлу не заданий ні в args, ні в змінній середовища FILE_PATH!"
        logging.error(error_msg)
        sys.stderr.write(f"Помилка: {error_msg}\n")
        sys.exit(1)

    files_list = raw_paths.split(":")
    logging.info(f"Знайдено об'єктів для обробки: {len(files_list)}")

    for path in files_list:
        clean_path = path.strip()
        if clean_path:
            process_single_file(clean_path)

    logging.info("Роботу програми завершено успішно.\n")


if __name__ == "__main__":
    main()
