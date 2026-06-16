def compress_rle(text):
    if not text:
        return ""

    result = []
    count = 1
    current = text[0]

    for char in text[1:]:
        if char == current:
            count += 1
        else:
            result.append(f"{count}{current}")
            current = char
            count = 1

    result.append(f"{count}{current}")

    return "".join(result)


def decompress_rle(compressed):
    result = ""
    count = ""

    for char in compressed:
        if char.isdigit():
            count += char
        else:
            result += char * int(count)
            count = ""

    return result


def test_rle():
    assert compress_rle("AAAA") == "4A"
    assert compress_rle("AABBCC") == "2A2B2C"
    assert compress_rle("ABC") == "1A1B1C"

    assert decompress_rle("4A") == "AAAA"
    assert decompress_rle("2A2B2C") == "AABBCC"
    assert decompress_rle("1A1B1C") == "ABC"

    assert decompress_rle(
        compress_rle("AAABBBCCCCDDD")
    ) == "AAABBBCCCCDDD"

    print("Усі тести успішно пройдено.")


test_rle()