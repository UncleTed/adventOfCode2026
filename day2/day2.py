import math

file_name = "long.txt"


class Waypoints:
    def __init__(self) -> None:
        self.waypoint = ["r", "o", "y", "g", "b", "v"]

    def __getitem__(self, key):
        pass


def get_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        lines = [line.rstrip() for line in f]
    return lines

waypoints = "roygbv"


def day1():
    current_location = "r"
    total_distance = 0
    program = get_input(file_name)
    for desired_location in program[0]:
        d = waypoints.index(desired_location) - waypoints.index(current_location)
        if d > 0:
            total_distance += d
        else:
            total_distance += len(waypoints) + d
        print(f"{desired_location} -> {d} -> {total_distance}")
        current_location = desired_location
    print("day 1: ", total_distance)


def sort_me(x):
    index = waypoints.index(x)
    if index == 0:
        return 0
    else:
        return len(waypoints) - index


def day2():
    pass



if __name__ == "__main__":
    day1()
    day2()

