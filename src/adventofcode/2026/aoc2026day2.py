YEAR = 2026
DAY = 2


DISTANCES: dict[tuple[str, ...], int] = {}


def get_dist(wp1: str, wp2: str) -> int:
    from adventofcode.utils.util import is_empty

    global DISTANCES

    if is_empty(DISTANCES):
        pattern = "roygbv"
        from itertools import product

        tuples = list(product(pattern, repeat=2))
        for tup in tuples:
            diff = pattern.find(tup[1]) - pattern.find(tup[0])
            if diff <= 0:
                diff += len(pattern)
            DISTANCES[tup] = diff
    return DISTANCES.get((wp1, wp2), -1)


def calc(this_line: str) -> int:
    total = 0
    c = "r"
    for next_wp in this_line:
        total += get_dist(c, next_wp)
        c = next_wp
    return total


def new_calc(this_line: str) -> int:
    total = 0
    c = "r"
    sorted_line = sort_line_by_cur(line=this_line, cur=c)
    while len(sorted_line) > 0:
        next_wp = sorted_line[-1]
        sorted_line = sorted_line[:-1]
        total += get_dist(c, next_wp)
        if c != next_wp:
            c = next_wp
            sorted_line = sort_line_by_cur(line=sorted_line, cur=c)
    return total


def sort_line_by_cur(cur: str, line: str) -> str:
    if len(line) <= 1:
        return line
    return "".join(sorted(line, key=lambda n: get_dist(cur, n)))


def part1(input_str: str) -> None:
    from adventofcode.utils.util import is_empty

    for line in [x for x in input_str.split("\n") if not is_empty(x)]:
        print(f"Day {DAY} Part 1: {line} -> {calc(line)}")


def part2(input_str: str) -> None:
    from adventofcode.utils.util import is_empty

    for line in [x for x in input_str.split("\n") if not is_empty(x)]:
        print(f"Day {DAY} Part 2: {line} -> {new_calc(line)}")


if __name__ == "__main__":
    with open(f"../../resources/{YEAR}/inputd{DAY}-a.txt", "r") as f:
        test_string = f.read()
        part1(test_string)

    with open(f"../../resources/{YEAR}/inputd{DAY}-b.txt", "r") as f:
        test_string = f.read()
        part2(test_string)

    with open(f"../../resources/{YEAR}/inputd{DAY}.txt", "r") as f:
        test_string = f.read()
        part1(test_string)
        part2(test_string)
