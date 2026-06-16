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


compressed_text = input(
    "Введіть стиснений рядок: "
)

print(
    "Розтиснений рядок:",
    decompress_rle(compressed_text)
)