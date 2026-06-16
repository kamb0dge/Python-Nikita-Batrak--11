import re
import sys


class ExpressionError(Exception):
    pass


def validate_expression(expression):
    allowed = r'^[0-9+\-*/^(). ]+$'

    if not re.match(allowed, expression):
        raise ExpressionError(
            "Вираз містить недопустимі символи."
        )


def calculate(expression):
    validate_expression(expression)

    expression = expression.replace("^", "**")

    try:
        result = eval(expression)
        return result

    except ZeroDivisionError:
        raise ExpressionError("Ділення на нуль.")

    except Exception:
        raise ExpressionError(
            "Некоректний математичний вираз."
        )


try:
    expression = input(
        "Введіть математичний вираз: "
    )

    result = calculate(expression)

    print("Результат:", result)

except ExpressionError as error:
    print(error, file=sys.stderr)

# Тест

def test_calculator():
    assert calculate("2+2") == 4
    assert calculate("10-3") == 7
    assert calculate("5*4") == 20
    assert calculate("20/5") == 4
    assert calculate("2^3") == 8
    assert calculate("(2+3)*4") == 20
    assert calculate("10/(2+3)") == 2

    try:
        calculate("10/0")
        assert False
    except ExpressionError:
        pass

    try:
        calculate("2+a")
        assert False
    except ExpressionError:
        pass

    print("Усі тести успішно пройдено.")


test_calculator()