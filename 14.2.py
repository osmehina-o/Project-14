class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Ресторан: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")

class IceCreamStand(Restaurant):

    def __init__(
        self,
        restaurant_name,
        location,
        working_hours,
        cuisine_type="Кафе-мороженое",
    ):
        super().__init__(restaurant_name, cuisine_type)

        self.location = location
        self.working_hours = working_hours


        self.flavors = {
            "на палочке": [],
            "мягкое": [],
            "в стаканчике": [],
            "шарики": [],
        }

    def show_menu(self):
        print(f"\nМеню кафе '{self.restaurant_name}':")
        print(f"Адрес: {self.location} | Часы работы: {self.working_hours}")
        for ice_type, tastes in self.flavors.items():
            tastes_list = ", ".join(tastes) if tastes else "нет в наличии"
            print(f"Мороженое {ice_type}: {tastes_list}")

    def add_flavor(self, ice_type, flavor):
        if ice_type in self.flavors:
            if flavor not in self.flavors[ice_type]:
                self.flavors[ice_type].append(flavor)
                print(f"Добавлено: {flavor} (тип: {ice_type})")
        else:
            print(f"Тип мороженого '{ice_type}' не поддерживается.")

    def remove_flavor(self, ice_type, flavor):
        if ice_type in self.flavors and flavor in self.flavors[ice_type]:
            self.flavors[ice_type].remove(flavor)
            print(f"Удалено: {flavor} (тип: {ice_type})")
        else:
            print(f"Сорт '{flavor}' типа '{ice_type}' не найден.")

    def has_flavor(self, flavor):
        found_types = []
        for ice_type, tastes in self.flavors.items():
            if flavor in tastes:
                found_types.append(ice_type)

        if found_types:
            print(
                f"Cорт '{flavor}' есть в наличии. Варианты: {', '.join(found_types)}."
            )
            return True
        print(f"Cорта '{flavor}' сейчас нет в наличии.")
        return False


    def get_popsicle_flavors(self):
        return self.flavors.get("на палочке", [])

    def get_soft_ice_cream_flavors(self):
        return self.flavors.get("мягкое", [])



cafe = IceCreamStand(
    "Мороженица", "ул. Мороженое, д. 10", "с 10:00 до 22:00"
)

print("Наполнение меню:")
cafe.add_flavor("на палочке", "Эскимо")
cafe.add_flavor("на палочке", "Фруктовый лед")
cafe.add_flavor("мягкое", "Ванильное")
cafe.add_flavor("мягкое", "Шоколадное")
cafe.add_flavor("в стаканчике", "Фисташковое")

cafe.show_menu()

print("Проверка наличия:")
cafe.has_flavor("Ванильное")
cafe.has_flavor("Клубничное")
print()

print("Поиск по типам:")
print(f"Все мягкое мороженое: {cafe.get_soft_ice_cream_flavors()}")

print("Изменение меню:")
cafe.remove_flavor("на палочке", "Фруктовый лед")
cafe.show_menu()