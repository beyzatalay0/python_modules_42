class Plant:
    def __init__(self, name: str, height: float, age_in_days: int) -> None:
        self._name = name
        self._height = height
        self._age_in_days = age_in_days

    def show(self) -> None:
        print(
            f"Plant created: {self._name}: {self._height}cm, "
            f"{self._age_in_days} days old"
        )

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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    rose.show()
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-3.0)
    rose.set_age(-12)
    print()
    print(
        f"Current state: Rose: {rose.get_height()}cm, "
        f"{rose.get_age()} days old"
    )
