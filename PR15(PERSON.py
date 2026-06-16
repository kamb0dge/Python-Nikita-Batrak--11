class Person:

    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def show_info(self):
        print(
            f"Ім'я: {self.name}, "
            f"Вік: {self.age}, "
            f"Місто: {self.city}"
        )


person = Person(
    "Іван",
    20,
    "Київ"
)

person.show_info()