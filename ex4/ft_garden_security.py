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


def ft_garden_security() -> None:
    print("=== Garden Securiry System ===")
    rose = Plant("Rose", 15.0, 10)
    print("created: ", end="")
    rose.show()
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-50.0)
    rose.set_age(-60)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
