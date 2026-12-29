import itertools
import math

YEAR = 2026
DAY = 4

chars = "roygbv"

def count_chars(source: str) -> dict[str, int]:
    rv: dict[str, int] = {}
    for c in source:
        rv[c] = rv.get(c, 0) + 1
    return rv


def unknown(source: str) -> list[str]:
    return ["".join(x) for x in itertools.product(*[chars if char == "?" else char for char in source])]


def min_pattern(final_str: str) -> str:
    m_patterns = [final_str]
    t_len = len(final_str)
    m_len = 1
    min_p = final_str
    min_ins = t_len

    while m_len < t_len:
        m_sub = final_str[:m_len]
        if m_sub not in m_patterns:
            m_patterns.append(m_sub)
        m_len += 1

    for m_p in m_patterns:
        my_s = m_p * math.floor(t_len / len(m_p))
        d = t_len - len(my_s)
        if d > 0:
          my_s = my_s + m_p[:d]

        if my_s == final_str and len(m_p) < min_ins:
            min_p = m_p
            min_ins = len(m_p)
    return min_p

# with open(f"../../../resources/{YEAR}/inputd{DAY}.txt", "r") as f:
#     test_string = f.read()
#     solutions = []
#     total = 0
#     i = 1
#     for l in [line.strip() for line in test_string.split("\n")]:
#         char_counts = count_chars(l)
#         if len(char_counts) == 1 or (len(char_counts) == 2 and "?" in char_counts):
#             solutions.append((l, 1))
#             print(f"{i}: {l} = 1")
#             total += 1
#         else:
#             min_solution = len(l)
#             strings = unknown(l)
#             for s in strings:
#                 s_counts = count_chars(s)
#                 if len(s_counts) == 1 or (len(s_counts) == 2 and "?" in s_counts):
#                     min_solution = 1
#                     break
#                 else:
#                     m_pattern = min_pattern(s)
#                     min_solution = min(min_solution, len(m_pattern))
#             solutions.append((l, min_solution))
#             print(f"{i}: {l} = {min_solution}")
#             total += min_solution
#         i += 1
#     print(f"Day {DAY} Part 1: {total}")

with open(f"../../../resources/{YEAR}/inputd{DAY}-b.txt", "r") as f:
    test_string = f.read().replace("\n", "").strip()
    total = 0

    char_counts = count_chars(test_string)
    if len(char_counts) == 1 or (len(char_counts) == 2 and "?" in char_counts):
        total += 1
    else:
        min_solution = len(test_string)
        strings = unknown(test_string)
        for s in strings:
            s_counts = count_chars(s)
            if len(s_counts) == 1 or (len(s_counts) == 2 and "?" in s_counts):
                min_solution = 1
                break
            else:
                m_pattern = min_pattern(s)
                min_solution = min(min_solution, len(m_pattern))
        total = min_solution
    print(f"Day {DAY} Part 2: {total}")
