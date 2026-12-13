"""Gongfu-style steep schedule: each infusion adds a few seconds as the leaf unfurls."""
import sys


def schedule(first: float = 10, step: float = 5, count: int = 8) -> list[float]:
    """Steep seconds for each infusion (first, then +step each time)."""
    return [first + step * i for i in range(count)]


if __name__ == "__main__":
    first = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    for i, s in enumerate(schedule(first), 1):
        print(f"infusion {i}: {s:g}s")
