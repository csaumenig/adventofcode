YEAR = 2026
DAY = 1


def load_counts(file_name: str) -> dict[int, int]:
    from adventofcode.utils.util import is_empty

    counts: dict[int, int] = {}
    with open(file_name, "r") as f:
        test_string = f.read()
        for line in test_string.split("\n"):
            if not is_empty(line.strip()):
                code = int(line.strip())
                times = counts.get(code, 0)
                counts[code] = times + 1

    return counts


def part1(counts: dict[int, int]) -> None:
    total = 0
    num = 0
    for key, value in sorted(counts.items(), key=lambda item: item[1], reverse=True):
        if total == 0:
            total = key
        else:
            total *= key
        num += 1
        if num == 3:
            break
    print(f"Day {DAY} Part 1: {total}")


def part2(counts: dict[int, int]) -> None:
    total = 0
    num = 0
    for key, value in sorted(counts.items(), key=lambda item: item[1]):
        if total == 0:
            total = key
        else:
            total *= key
        num += 1
        if num == 3:
            break
    print(f"Day {DAY} Part 2: {total}")


if __name__ == "__main__":
    a_counts = load_counts(f"../../resources/{YEAR}/inputd{DAY}-a.txt")
    part1(a_counts)
    part2(a_counts)

    f_counts = load_counts(f"../../resources/{YEAR}/inputd{DAY}.txt")
    part1(f_counts)
    part2(f_counts)
