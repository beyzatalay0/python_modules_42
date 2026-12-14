class Plant:
    def __init__(self, name: str, height: float, age_in_days: int) -> None:
        self.name = name
        self.height = height
        self.age_in_days = age_in_days

    def grow(self) -> None:
        self.height += 0.8
        self.height = round(self.height, 2)

    def age(self) -> None:
        self.age_in_days += 1

    def show(self) -> None:
        print(
            f"Created: {self.name}: {self.height}cm, "
            f"{self.age_in_days} days old"
            )


if __name__ == "__main__":

    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)

    plants = [rose, oak, cactus, sunflower, fern]

    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.show()
