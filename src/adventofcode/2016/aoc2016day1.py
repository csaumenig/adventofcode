from __future__ import annotations
from adventofcode.models.grid import Point

YEAR = 2016
DAY = 1


def get_current_direction(start: str, turn: str) -> str:
    if start == "N":
        if turn == "R":
            return "E"
        return "W"
    elif start == "S":
        if turn == "R":
            return "W"
        return "E"
    elif start == "E":
        if turn == "R":
            return "S"
        return "N"
    elif start == "W":
        if turn == "R":
            return "N"
        return "S"
    raise ValueError("Unknown Start")


def move(start: Point, direction: str, distance: int) -> Point:
    if direction == "N":
        return Point(start.x, start.y + distance)
    elif direction == "S":
        return Point(start.x, start.y - distance)
    elif direction == "E":
        return Point(start.x + distance, start.y)
    elif direction == "W":
        return Point(start.x - distance, start.y)
    else:
        raise ValueError("Unknown Direction")


file_name = f"../../resources/{YEAR}/inputd{DAY}-a.txt"
with open(file_name, "r") as f:
    for line in [l.strip() for l in f.readlines()]:
        position = Point(0, 0)
        cur_dir = "N"
        visited = [position]
        loc = None
        for instruction in [i.strip() for i in line.split(",")]:
            cur_dir = get_current_direction(cur_dir, instruction[0:1])
            dis = int(instruction[1:])
            position, visited = move_2(position, cur_dir, dis, visited)

            if position in visited:
                if not loc:
                    loc = Point(position.x, position.y)
            else:
                visited.append(position)

        print(
            f"Part1: Start (0,0), moves to {position}, a distance of {abs(position.x) + abs(position.y)}."
        )
        if loc:
            print(
                f"Part2: Start (0,0), moves to {loc}, a distance of {abs(loc.x) + abs(loc.y)}."
            )
        position = Point(0, 0)
        cur_dir = "N"
        visited = []
        loc = None
