import os
import sys

STORAGE_DIR = "snippets"

os.makedirs(STORAGE_DIR, exist_ok=True)


def create_snippet(filename):
    print("Введіть текст. Для завершення натисніть Ctrl+Z та Enter:")

    content = sys.stdin.read()

    filepath = os.path.join(
        STORAGE_DIR,
        filename
    )

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as file:
        file.write(content)

    print("Файл створено.")


def list_snippets():
    files = os.listdir(STORAGE_DIR)

    if not files:
        print("Файлів немає.")
        return

    print("Список файлів:")

    for file in files:
        print(file)


def delete_snippet(filename):
    filepath = os.path.join(
        STORAGE_DIR,
        filename
    )

    if os.path.exists(filepath):
        os.remove(filepath)
        print("Файл видалено.")
    else:
        print("Файл не знайдено.")


if len(sys.argv) < 2:
    print(
        "Використання:\n"
        "python app.py create <ім'я>\n"
        "python app.py list\n"
        "python app.py delete <ім'я>"
    )
    sys.exit()

command = sys.argv[1]

if command == "create":

    if len(sys.argv) < 3:
        print("Вкажіть ім'я файлу.")
    else:
        create_snippet(sys.argv[2])

elif command == "list":
    list_snippets()

elif command == "delete":

    if len(sys.argv) < 3:
        print("Вкажіть ім'я файлу.")
    else:
        delete_snippet(sys.argv[2])

else:
    print("Невідома команда.")