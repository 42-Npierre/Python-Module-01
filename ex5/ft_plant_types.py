class plant:
    def __init__(self, name: str, height: float, age: int):
        self._name = name
        if (height < 0):
            self._height = 10.0
            print(f"{self._name}: Error, height can't be negative")
            print(f"{self._name}: Set default height to {self._height}cm")
        else:
            self._height = height
        if (age < 0):
            self._age = 1
            print(f"{self._name}: Error, age can't be negative")
            print(f"{self._name}: Set default age to {self._age} days")
        else:
            self._age = age
        self._growpot = round(height / 100, 2)
        self._fullgrowth = 0.0

    def age_increase(self) -> None:
        self._age = self._age + 1

    def grow(self) -> None:
        self._height = round(self._height + self._growpot, 2)
        self._fullgrowth += self._growpot

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = round(new_height, 2)
        print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = new_age
        print(f"Age updated: {self._age} days")

    def get_height(self) -> None:
        print(f"{self._name}: Current height: {self._height}cm")

    def get_age(self) -> None:
        print(f"{self._name}: Current age: {self._age} days")


class Tree(plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of {self._height}"
              f"cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")


class Flower(plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._is_bloom = False

    def bloom(self) -> None:
        self._is_bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self._is_bloom):
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Vegetable(plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def age_and_grow(self) -> None:
        super().age_increase()
        super().grow()
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritionnal value: {self._nutritional_value}")


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    print()
    print("=== Flower")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    print("=== Tree")
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        tomato.age_and_grow()
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
