from __future__ import annotations

YEAR = 2015
DAY = 25


def part1(file_name: str) -> None:
    total = 0
    print(f"AOC {YEAR} Day {DAY} Part 1: Total: {total}")


def part2(file_name: str) -> None:
    total = 0
    with open(file_name, "r") as f:
        for line in [l.strip() for l in f.readlines()]:
            print(line)
    print(f"AOC {YEAR} Day {DAY} Part 2: Total: {total}")


example_file = f"../../resources/{YEAR}/inputd{DAY}-a.txt"
src_file = f"../../resources/{YEAR}/inputd{DAY}.txt"

ex_lines = []
with open(example_file, "r") as ef:
    for line in [l.strip() for l in ef.readlines()]:
        ex_lines.append(line)

src_lines = []
with open(src_file, "r") as sf:
    for line in [l.strip() for l in sf.readlines()]:
        src_lines.append(line)


def sum_to_n(n: int) -> int:
    if n > 0:
        return (n * (n - 1)) // 2
    return 0


def get_col_one(row):
    if row > 0:
        return ((row - 1) * row // 2) + 1
    return 0


def get_value(r, c):
    return sum_to_n(r) + 1 + sum_to_n(c) + ((c - 1) * r)


tgt_row = 2981
tgt_col = 3075
tgt_space = get_value(tgt_row, tgt_col)
print(f"Target Space {tgt_space}")
start = 20151125
value = 0
for _ in range(tgt_space - 1):
    if value == 0:
        value = start
    else:
        value *= 252533
        value = value % 33554393
print(f"Part 1: {value}")
