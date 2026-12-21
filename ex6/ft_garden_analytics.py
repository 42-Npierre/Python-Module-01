class Plant:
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
        self.stats = self.Stats()

    class Stats:
        def __init__(self) -> None:
            self._grows_number = 0
            self._ages_number = 0
            self._shows_number = 0
            self._produce_shade_number = 0

        def grows_set(self) -> None:
            self._grows_number += 1

        def ages_set(self) -> None:
            self._ages_number += 1

        def shows_set(self) -> None:
            self._shows_number += 1

        def grows_get(self) -> int:
            return (self._grows_number)

        def ages_get(self) -> int:
            return (self._ages_number)

        def shows_get(self) -> int:
            return (self._shows_number)

        def produce_shade_set(self) -> None:
            self._produce_shade_number += 1

        def produce_shade_get(self) -> int:
            return (self._produce_shade_number)

    def get_stats(self) -> None:
        print(f"[statistics for {self._name}]")
        print(f"Stats: {self.stats.grows_get()} grow, "
              f"{self.stats.ages_get()} age, {self.stats.shows_get()} show")

    def age_increase(self) -> None:
        self.stats.ages_set()
        self._age = self._age + 1

    def grow(self) -> None:
        self.stats.grows_set()
        self._height = round(self._height + self._growpot, 2)
        self._fullgrowth += self._growpot

    def show(self) -> None:
        self.stats.shows_set()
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

    @staticmethod
    def check_age(plant_age: int) -> bool:
        if (plant_age > 365):
            return (True)
        return (False)

    @classmethod
    def anonymous(cls) -> "Plant":
        return (cls("Unknown plant", 0.0, 0))


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        self.stats.produce_shade_set()
        print(f"Tree {self._name} now produces a shade of {self._height}"
              f"cm long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def get_stats(self) -> None:
        print(f"[statistics for {self._name}]")
        print(f"Stats: {self.stats.grows_get()} grow, "
              f"{self.stats.ages_get()} age, {self.stats.shows_get()} show")
        print(f"Shade: {self.stats.produce_shade_get()}")


class Flower(Plant):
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
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seed = 0

    def show(self) -> None:
        super().show()
        if (self._is_bloom):
            self._seed = 42
        print(f" Seeds: {self._seed}")

    def age_and_grow(self) -> None:
        super().age_increase()
        super().grow()


class Vegetable(Plant):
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

    def get_stats(self) -> None:
        print(f"[statistics for {self._name}]")
        print(f"Stats: {self.stats.grows_get()} grow,"
              f"{self.stats.ages_get()} age, {self.stats.shows_get()} show")


def ft_stats(plant: "Plant") -> None:
    plant.get_stats()


def ft_garden_analytics() -> None:
    print("=== Garden Plant Types ===")
    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    print()
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print()
    print("=== Flower")
    rose.show()
    ft_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    ft_stats(rose)
    print()
    print("=== Tree")
    oak.show()
    ft_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    ft_stats(oak)
    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.age_and_grow()
    sunflower.bloom()
    sunflower.show()
    ft_stats(sunflower)
    print()
    print("=== Anonymous")
    Weird_plant = Plant.anonymous()
    Weird_plant.show()
    ft_stats(Weird_plant)


if __name__ == "__main__":
    ft_garden_analytics()
