from math_utils import Calculator


calc = Calculator()

print("1 - Додавання")
print("2 - Віднімання")
print("3 - Множення")
print("4 - Ділення")

choice = input(
    "Оберіть операцію: "
)

a = float(input("Перше число: "))
b = float(input("Друге число: "))

if choice == "1":
    print(calc.add(a, b))

elif choice == "2":
    print(calc.subtract(a, b))

elif choice == "3":
    print(calc.multiply(a, b))

elif choice == "4":
    print(calc.divide(a, b))

else:
    print("Невірний вибір.")