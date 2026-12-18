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


def ft_plant_factory() -> None:
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)
    plants = [rose, oak, cactus, sunflower, fern]
    for i in range(5):
        print("created: ", end="")
        plants[i].show()


if __name__ == "__main__":
    ft_plant_factory()
