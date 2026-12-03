import math


def get_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        lines = [line.rstrip() for line in f]
    return lines


def day1():
    lines = get_input("long.txt")
    common_ids: dict[str, int] = {}
    for l in lines:
        try:
            common_ids[str(l)] += common_ids[str(l)]
        except KeyError:
            common_ids[str(l)] = 1
    sorted_ids = sorted(common_ids.items(), key=lambda item: item[1], reverse=True)[0:3]
    print(sorted_ids)
    print(math.prod([int(x[0]) for x in sorted_ids]))


def day2():
    lines = get_input("long.txt")

    common_ids: dict[str, int] = {}
    for l in lines:
        try:
            common_ids[str(l)] += common_ids[str(l)]
        except KeyError:
            common_ids[str(l)] = 1
    sorted_ids = sorted(common_ids.items(), key=lambda item: item[1])[0:3]
    print(math.prod([int(x[0]) for x in sorted_ids]))


if __name__ == "__main__":
    day1()
    day2()
