"""Run-length view of a number's rods: how many equal rods in a row."""
from itertools import groupby


def runs(n: int) -> list[tuple[str, int]]:
    """Return (digit, length) groups left to right."""
    return [(d, len(list(g))) for d, g in groupby(str(abs(n)))]


def longest_run(n: int) -> tuple[str, int]:
    """Digit and length of the longest run (first one wins ties)."""
    return max(runs(n), key=lambda r: r[1])


def describe(n: int) -> str:
    return " ".join(f"{d}x{k}" for d, k in runs(n))


if __name__ == "__main__":
    assert runs(112223) == [("1", 2), ("2", 3), ("3", 1)]
    assert longest_run(5000) == ("0", 3)
    assert describe(77) == "7x2"
    for n in (112223, 5000, 1234, 99999):
        print(n, "->", describe(n), "| longest", longest_run(n))
    print("ok")
