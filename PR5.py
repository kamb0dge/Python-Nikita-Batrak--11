from datetime import datetime
import sys


class InvalidDateFormatError(Exception):
    pass


class DateOrderError(Exception):
    pass


def parse_date(date_str):
    try:
        return datetime.strptime(date_str, "%d.%m.%Y")
    except ValueError:
        raise InvalidDateFormatError(
            "Неправильний формат дати. Використовуйте ДД.ММ.РРРР."
        )


def days_between(date1_str, date2_str):
    date1 = parse_date(date1_str)
    date2 = parse_date(date2_str)

    if date2 < date1:
        raise DateOrderError(
            "Друга дата не може бути раніше за першу."
        )

    return (date2 - date1).days


try:
    first_date = input("Введіть першу дату (ДД.ММ.РРРР): ")
    second_date = input("Введіть другу дату (ДД.ММ.РРРР): ")

    result = days_between(first_date, second_date)

    print(f"Кількість днів між датами: {result}")

except InvalidDateFormatError as error:
    print(error, file=sys.stderr)

except DateOrderError as error:
    print(error, file=sys.stderr)

