a = 1
b = -2
c = -3

start = float(input("Від: "))
end = float(input("До: "))
step = float(input("Крок: "))

if step <= 0:
    print("Крок повинен бути більшим за 0.")
else:
    x = start

    while x <= end:
        y = a * x ** 2 + b * x + c

        print(f"x = {x:.2f}, y = {y:.2f}")

        x += step