import os
import sys
import logging
import hashlib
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


def format_size(size_in_bytes):
    if size_in_bytes >= 1024 * 1024:
        return f"{size_in_bytes} ({round(size_in_bytes / (1024 * 1024))}M)"
    elif size_in_bytes >= 1024:
        return f"{size_in_bytes} ({round(size_in_bytes / 1024)}k)"
    return f"{size_in_bytes} (bytes)"


def get_sha256(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()


def analyze_text_file(file_path):
    text_extensions = ('.txt', '.py', '.json', '.md', '.csv', '.log', '.xml', '.html', '.cfg')
    _, ext = os.path.splitext(file_path.lower())

    if ext in text_extensions:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines_count = content.count('\n') + (1 if content and not content.endswith('\n') else 0)
                words_count = len(content.split())
                return lines_count, words_count
        except Exception as e:
            logging.warning(f"Не вдалося прочитати текстовий вміст {file_path}: {e}")
    return None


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

    checksum = get_sha256(file_path)
    pretty_size = format_size(file_size_bytes)
    text_info = analyze_text_file(file_path)

    logging.info(f"Успішно оброблено файл: {file_name}")

    sys.stdout.write(f"--- Інформація про файл: {file_name} ---\n")
    sys.stdout.write(f"Повний шлях: {os.path.abspath(file_path)}\n")
    sys.stdout.write(f"Розмір: {pretty_size}\n")
    sys.stdout.write(f"SHA256: {checksum}\n")
    sys.stdout.write(f"Дата останньої зміни: {formatted_time}\n")

    if text_info:
        sys.stdout.write(f"Кількість рядків: {text_info[0]}\n")
        sys.stdout.write(f"Кількість слів: {text_info[1]}\n")

    sys.stdout.write("\n")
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
