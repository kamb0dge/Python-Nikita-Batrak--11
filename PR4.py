import re
import sys


# Власні типи виключень
class InvalidEmailError(Exception):
    pass


class PasswordLengthError(Exception):
    pass


class PasswordUppercaseError(Exception):
    pass


class PasswordLowercaseError(Exception):
    pass


class PasswordDigitError(Exception):
    pass


class PasswordSpecialCharError(Exception):
    pass


# Функція перевірки email
def validate_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not re.match(pattern, email):
        raise InvalidEmailError(
            "Некоректна адреса електронної пошти."
        )


# Функція перевірки пароля
def validate_password(password):

    if len(password) < 15:
        raise PasswordLengthError(
            "Пароль повинен містити не менше 15 символів."
        )

    if not any(char.isupper() for char in password):
        raise PasswordUppercaseError(
            "Пароль повинен містити хоча б одну велику літеру."
        )

    if not any(char.islower() for char in password):
        raise PasswordLowercaseError(
            "Пароль повинен містити хоча б одну малу літеру."
        )

    if not any(char.isdigit() for char in password):
        raise PasswordDigitError(
            "Пароль повинен містити хоча б одну цифру."
        )

    special_symbols = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|"

    if not any(char in special_symbols for char in password):
        raise PasswordSpecialCharError(
            "Пароль повинен містити хоча б один спеціальний символ."
        )


# Головна частина програми
try:
    email = input("Введіть email: ")
    password = input("Введіть пароль: ")

    validate_email(email)
    validate_password(password)

    print("Дані введено коректно.")

except InvalidEmailError as error:
    print(error, file=sys.stderr)

except PasswordLengthError as error:
    print(error, file=sys.stderr)

except PasswordUppercaseError as error:
    print(error, file=sys.stderr)

except PasswordLowercaseError as error:
    print(error, file=sys.stderr)

except PasswordDigitError as error:
    print(error, file=sys.stderr)

except PasswordSpecialCharError as error:
    print(error, file=sys.stderr)

finally:
    print("Перевірку завершено.")