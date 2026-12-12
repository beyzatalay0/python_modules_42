def print_harvest(i: int, day: int) -> None:
    if (i <= day):
        print(f"Day {i}")
        print_harvest(i+1, day)


def ft_count_harvest_recursive() -> None:
    day = int(input("Days until harvest: "))
    print_harvest(1, day)
    print("Harvest time!")
