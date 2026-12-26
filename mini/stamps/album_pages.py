"""Plan how many album pages a collection needs, given pocket grids and per-set page breaks."""
from __future__ import annotations

from math import ceil


def pages_needed(set_sizes: list[int], rows: int, cols: int, new_page_per_set: bool) -> int:
    """Pages for sets of stamps, each pocket holding one stamp."""
    per = rows * cols
    if per <= 0:
        raise ValueError("grid must be positive")
    if new_page_per_set:
        return sum(ceil(s / per) for s in set_sizes if s > 0)
    return ceil(sum(set_sizes) / per)


if __name__ == "__main__":
    sets = [12, 7, 30, 4, 18]
    a = pages_needed(sets, 4, 3, True)
    b = pages_needed(sets, 4, 3, False)
    print(f"sets {sets}: {a} pages with page breaks, {b} packed")
    assert (a, b) == (1 + 1 + 3 + 1 + 2, ceil(71 / 12)) and b <= a
    assert pages_needed([], 2, 2, True) == 0
    print("ok")
