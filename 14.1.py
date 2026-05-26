class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Ресторан: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")

class IceCreamStand(Restaurant):

    def __init__(self, restaurant_name, cuisine_type="Кафе-мороженое"):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = []

    def show_flavors(self):
        print(f"В кафе '{self.restaurant_name}' в наличии:")
        if self.flavors:
            for flavor in self.flavors:
                print(f"{flavor}")
        else:
            print("Мороженое закончилось")


my_ice_cream_stand = IceCreamStand("Мороженица")

my_ice_cream_stand.flavors = [
    "Ванильное",
    "Шоколадное",
    "Клубничное",
    "Фисташковое",
]

my_ice_cream_stand.describe_restaurant()
print()

my_ice_cream_stand.show_flavors()