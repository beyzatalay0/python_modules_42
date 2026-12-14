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
        print(f"{self.name}: {self.height}cm, {self.age_in_days} days old")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    rose.show()
    initial_height = rose.height

    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()

    print(f"Growth this week: {round(rose.height - initial_height, 2)}cm")
