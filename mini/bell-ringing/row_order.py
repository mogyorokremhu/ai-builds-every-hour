"""Order of a change-ringing row: how many times it must be rung to return to rounds."""
from __future__ import annotations

from math import lcm


def cycles(row: list[int]) -> list[int]:
    """Cycle lengths of the permutation taking rounds (1..n) to `row`."""
    seen = [False] * len(row)
    out = []
    for start in range(len(row)):
        if seen[start]:
            continue
        n, i = 0, start
        while not seen[i]:
            seen[i] = True
            i = row[i] - 1
            n += 1
        out.append(n)
    return out


def order(row: list[int]) -> int:
    """Smallest k such that applying the row k times gives rounds."""
    return lcm(*cycles(row))


if __name__ == "__main__":
    for name, row in (("rounds", [1, 2, 3, 4, 5, 6]), ("queens", [1, 3, 5, 2, 4, 6]),
                      ("tittums", [1, 4, 2, 5, 3, 6]), ("whittingtons", [1, 2, 3, 4, 5, 6][::-1]),
                      ("odd", [2, 3, 1, 5, 6, 4])):
        print(f"{name:13s} {''.join(map(str, row))}  cycles={cycles(row)}  order={order(row)}")
