def letter_statistics(text):
    statistics = {}

    for char in text:
        if char.isalpha():
            char = char.lower()

            if char in statistics:
                statistics[char] += 1
            else:
                statistics[char] = 1

    return statistics


def test_letter_statistics():
    assert letter_statistics("aaa") == {
        "a": 3
    }

    assert letter_statistics("abc") == {
        "a": 1,
        "b": 1,
        "c": 1
    }

    assert letter_statistics("Aaa") == {
        "a": 3
    }

    assert letter_statistics("Hello") == {
        "h": 1,
        "e": 1,
        "l": 2,
        "o": 1
    }

    assert letter_statistics("") == {}

    print("Усі тести успішно пройдено.")


test_letter_statistics()