from dataclasses import dataclass

file_name = "long.txt"


@dataclass
class Point:
    x: int
    y: int


def get_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        lines = [line.rstrip() for line in f]
    return lines


def map_trees(trees: list[str]) -> list[Point]:
    map = []

    x = 0
    for line in trees:
        for index, dot in enumerate(list(line)):
            if dot == "#":
                map.append(Point(x, index))
        x = x + 1
    return map


def square_maker(point: Point, size: int) -> list[Point]:
    return [
        Point(point.x + size, point.y),
        Point(point.x, point.y + size),
        Point(point.x + size, point.y + size),
    ]


def day1():
    map = get_input(file_name=file_name)
    max_size = len(map)
    trees = map_trees(map)
    number_of_squares = 0
    for t in trees:
        for size in range(1, max_size - max(t.x, t.y)):
            square = square_maker(t, size=size)
            if all(s in trees for s in square):
                number_of_squares = number_of_squares + 1
    print("answer is: ", number_of_squares)


def day2():
    pass


if __name__ == "__main__":
    day1()
    day2()
