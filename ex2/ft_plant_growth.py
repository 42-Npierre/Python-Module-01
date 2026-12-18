class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.p_age = age
        self.growpot = round(height / 100, 2)
        self.fullgrowth = 0.0

    def age(self) -> None:
        self.p_age = self.p_age + 1

    def grow(self) -> None:
        self.height = round(self.height + self.growpot, 2)
        self.fullgrowth += self.growpot

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.p_age} days old")


def ft_plant_growth() -> None:
    rose = Plant("Rose", 25, 2)
    print("=== Garden Plant Growth ===")
    rose.show()
    for n in range(7):
        print(f"=== day {n + 1} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {rose.fullgrowth}cm")


if __name__ == "__main__":
    ft_plant_growth()
