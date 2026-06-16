class Car:

    def __init__(
        self,
        brand,
        model,
        year,
        color
    ):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color

    def show_info(self):
        print(
            f"Марка: {self.brand}\n"
            f"Модель: {self.model}\n"
            f"Рік: {self.year}\n"
            f"Колір: {self.color}"
        )

    def change_color(self, new_color):
        self.color = new_color


car = Car(
    "Toyota",
    "Corolla",
    2020,
    "Білий"
)

car.show_info()

car.change_color("Чорний")

print("\nПісля зміни кольору:")

car.show_info()