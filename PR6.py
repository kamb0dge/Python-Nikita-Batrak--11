MAX_RGB = 255


def hex_to_rgb(hex_color):
    if len(hex_color) != 7 or not hex_color.startswith("#"):
        raise ValueError("Невірний формат кольору. Використовуйте #RRGGBB")

    r = int(hex_color[1:3], 16)
    g = int(hex_color[3:5], 16)
    b = int(hex_color[5:7], 16)

    return r, g, b


def rgb_to_cmyk(r, g, b):
    if r == 0 and g == 0 and b == 0:
        return 0, 0, 0, 100

    r_prime = r / MAX_RGB
    g_prime = g / MAX_RGB
    b_prime = b / MAX_RGB

    k = 1 - max(r_prime, g_prime, b_prime)

    c = (1 - r_prime - k) / (1 - k)
    m = (1 - g_prime - k) / (1 - k)
    y = (1 - b_prime - k) / (1 - k)

    return (
        round(c * 100, 2),
        round(m * 100, 2),
        round(y * 100, 2),
        round(k * 100, 2)
    )


def rgb_to_hsl(r, g, b):
    r_prime = r / MAX_RGB
    g_prime = g / MAX_RGB
    b_prime = b / MAX_RGB

    maximum = max(r_prime, g_prime, b_prime)
    minimum = min(r_prime, g_prime, b_prime)

    delta = maximum - minimum

    l = (maximum + minimum) / 2

    if delta == 0:
        h = 0
        s = 0
    else:
        s = delta / (1 - abs(2 * l - 1))

        if maximum == r_prime:
            h = 60 * (((g_prime - b_prime) / delta) % 6)

        elif maximum == g_prime:
            h = 60 * (((b_prime - r_prime) / delta) + 2)

        else:
            h = 60 * (((r_prime - g_prime) / delta) + 4)

    return (
        round(h, 2),
        round(s * 100, 2),
        round(l * 100, 2)
    )


try:
    hex_color = input("Введіть колір у форматі HEX (#RRGGBB): ")

    r, g, b = hex_to_rgb(hex_color)

    c, m, y, k = rgb_to_cmyk(r, g, b)
    h, s, l = rgb_to_hsl(r, g, b)

    print(f"\nRGB: ({r}, {g}, {b})")

    print("\nCMYK:")
    print(f"C = {c}%")
    print(f"M = {m}%")
    print(f"Y = {y}%")
    print(f"K = {k}%")

    print("\nHSL:")
    print(f"H = {h}°")
    print(f"S = {s}%")
    print(f"L = {l}%")

except ValueError as error:
    print(error)