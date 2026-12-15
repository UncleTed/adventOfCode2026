import networkx as nx

import matplotlib.pyplot as plt

G = nx.Graph()
H = nx.Graph()
file_name = "long.txt"


def get_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        lines = [line.rstrip() for line in f]
    return lines

def day1():
    for l in get_input(file_name=file_name):
        if l.startswith("#"):
            continue
        parts = l.split(sep='-')
        for r in parts[1].split(sep=','):
            H.add_edge(parts[0], r)

    eccentricity = nx.eccentricity(H)
    sorted_list = sorted(eccentricity.items(), key=lambda item:item[1])
    print(sorted_list[0])
    # plt.subplot(111)
    # nx.draw(H, with_labels=True)
    # plt.show()

def day2():
    pass

if __name__ == "__main__":
    day1()
    day2()
