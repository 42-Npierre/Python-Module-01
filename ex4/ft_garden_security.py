class plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        if (height < 0):
            self._height = 10.0
            print(f"{self.name}: Error, height can't be negative")
            print(f"{self.name}: Set default height to {self._height}cm")
        else:
            self._height = height
        if (age < 0):
            self._age = 1
            print(f"{self.name}: Error, age can't be negative")
            print(f"{self.name}: Set default age to {self._age} days")
        else:
            self._age = age
        self.growpot = round(height / 100, 2)
        self.fullgrowth = 0.0

    def age_increase(self) -> None:
        self._age = self._age + 1

    def grow(self) -> None:
        self._height = round(self._height + self.growpot, 2)
        self.fullgrowth += self.growpot

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = round(new_height, 2)
        print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = new_age
        print(f"Age updated: {self._age} days")

    def get_height(self) -> None:
        print(f"{self.name}: Current height: {self._height}cm")

    def get_age(self) -> None:
        print(f"{self.name}: Current age: {self._age} days")


def ft_garden_security() -> None:
    print("=== Garden Securiry System ===")
    rose = plant("Rose", 15.0, 10)
    print("created: ", end="")
    plant.show(rose)
    print()
    plant.set_height(rose, 25.0)
    plant.set_age(rose, 30)
    print()
    plant.set_height(rose, -50.0)
    plant.set_age(rose, -60)
    print()
    print("Current state: ", end="")
    plant.show(rose)


if __name__ == "__main__":
    ft_garden_security()
