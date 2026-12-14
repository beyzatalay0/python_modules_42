class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, "
                f"{self._show_calls} show"
            )

    def __init__(self, name: str, height: float, age_in_days: int) -> None:
        self._name = name
        self._height = height
        self._age_in_days = age_in_days
        self._stats = self.Stats()

    @staticmethod
    def older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self._name}: {self._height}cm, {self._age_in_days} days old")

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {int(self._height)}cm")

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age_in_days = new_age
            print(f"Age updated: {self._age_in_days} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_in_days

    def grow(self) -> None:
        self._stats.record_grow()
        self._height += 0.8
        self._height = round(self._height, 2)

    def age(self) -> None:
        self._stats.record_age()
        self._age_in_days += 1
    
    def display_stats(self) -> None:
        print(f"[statistics for {self._name}]")
        self._stats.display()


class Flower(Plant):
    def __init__(self, name: str, height: float, age_in_days: int, color: str) -> None:
        super().__init__(name, height, age_in_days)
        self.color = color
        self._is_bloomed = False

    def grow(self) -> None:
        super().grow()
        self._height += 7.2
        self._height = round(self._height, 2)

    def bloom(self) -> None:
        self._is_bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self._is_bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float, age_in_days: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age_in_days)
        self.trunk_diameter = trunk_diameter
        self._shade_calls = 0

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(f"Tree {self._name} now produces a shade of {self._height}cm long and {self.trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def display_stats(self) -> None:
        super().display_stats()
        print(f"{self._shade_calls} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age_in_days: int, harvest_season: str) -> None:
        super().__init__(name, height, age_in_days)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def grow(self) -> None:
        super().grow()
        self._height += 1.3
        self._height = round(self._height, 2)

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

class Seed(Flower):
    def __init__(
        self, name: str, height: float, age_in_days: int, color: str
    ) -> None:
        super().__init__(name, height, age_in_days, color)
        self._seed_count = 0

    def grow(self) -> None:
        super().grow()
        self._height += 22
        self._height = round(self._height, 2)

    def age(self) -> None:
        super().age()
        self._age_in_days += 19

    def bloom(self) -> None:
        super().bloom()
        self._seed_count = 42
    
    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seed_count}")

def display_plant_stats(plant: Plant) -> None:
    plant.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(
        f"Is 30 days more than a year? -> "
        f"{Plant.older_than_year(30)}"
    )
    print(
        f"Is 400 days more than a year? -> "
        f"{Plant.older_than_year(400)}"
    )
    print()
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_plant_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    display_plant_stats(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_stats(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_plant_stats(sunflower)
    print()

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_plant_stats(anonymous)