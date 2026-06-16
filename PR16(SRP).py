class Book:

    def __init__(
        self,
        title,
        author,
        year
    ):
        self.title = title
        self.author = author
        self.year = year


class BookPrinter:

    def print_info(self, book):
        print(
            f"Назва: {book.title}\n"
            f"Автор: {book.author}\n"
            f"Рік: {book.year}"
        )


class BookUpdater:

    def update_title(
        self,
        book,
        new_title
    ):
        book.title = new_title


class BookStorage:

    def save(self, book):
        print(
            f"Книга '{book.title}' збережена."
        )


book = Book(
    "Міф про Сізіфа",
    "Альбер Камю",
    1942
)

printer = BookPrinter()
updater = BookUpdater()
storage = BookStorage()

printer.print_info(book)

updater.update_title(
    book,
    "Міф про Сізіфа"
)

storage.save(book)