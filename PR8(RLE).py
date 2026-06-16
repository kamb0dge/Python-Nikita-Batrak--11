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


text = input("Введіть рядок: ")

compressed = compress_rle(text)

print("Стиснений рядок:", compressed)

original_length = len(text)
compressed_length = len(compressed)

if original_length > 0:
    reduction = (
        (original_length - compressed_length)
        / original_length
    ) * 100

    print(f"Зменшення довжини: {reduction:.2f}%")