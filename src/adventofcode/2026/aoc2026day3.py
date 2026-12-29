import os

import itertools

import math

from adventofcode.models.grid import GridXY, Point, Square, new_gridxy_from_file

YEAR = 2026
DAY = 3


def read_grid(input_file_name: str) -> GridXY:
    return new_gridxy_from_file(input_file_name)


def distances(grid: GridXY) -> None:
    _distances = {}
    for p1, p2 in itertools.combinations(grid.cells_by_value("#"), 2):
        _distances[(p1, p2)] = distance(p1, p2)

    grouped: dict[int, list[tuple[Point, Point]]] = {}
    for k, v in _distances.items():
        my_list: list[tuple[Point, Point]] = grouped.get(v, [])
        my_list.append(k)
        grouped[v] = sorted(my_list, key=lambda x: (x[0].x, x[0].y, x[1].x, x[1].y))
    sorted_by_dist = dict(sorted(grouped.items()))

    from pprint import pp
    for dist, sides in sorted_by_dist.items():
        if dist * 2 in sorted_by_dist:
            print(f'side: {dist}, diagonal: {dist * 2}')
    pp(sorted_by_dist)


def grid_it(input_file_name: str) -> None:
    total_part1 = 0
    my_grid = read_grid(input_file_name)
    print(my_grid)
    distances(my_grid)
    # Note: The very first run includes ~1 second of compilation time
    # total_part2 = search_combinations(all_trees)
    # print(f"Day {DAY} Part 2 ({os.path.basename(input_file_name)}): {total_part2}")


def distance(p1: Point,
             p2: Point) -> int:
    a2b2 = (p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2
    return a2b2


if __name__ == "__main__":
    # file_name = f"../../../resources/{YEAR}/inputd{DAY}-1sq-1.txt"
    # grid_it(file_name)
    # file_name = f"../../../resources/{YEAR}/inputd{DAY}-1sq-2.txt"
    # grid_it(file_name)
    # file_name = f"../../../resources/{YEAR}/inputd{DAY}-1sq-3.txt"
    # grid_it(file_name)
    # file_name = f'../../../resources/{YEAR}/inputd{DAY}-1sq-4.txt'
    # grid_it(file_name)
    file_name = f'../../../resources/{YEAR}/inputd{DAY}-6sq-1.txt'
    grid_it(file_name)
    file_name = f'../../../resources/{YEAR}/inputd{DAY}-6sq-2.txt'
    grid_it(file_name)
    file_name = f'../../../resources/{YEAR}/inputd{DAY}-5sq-1.txt'
    grid_it(file_name)
    # file_name = f'../../../resources/{YEAR}/inputd{DAY}-196sq-1.txt'
    # grid_it(file_name)
    # file_name = f'../../../resources/{YEAR}/inputd{DAY}.txt'
    # grid_it(file_name)
