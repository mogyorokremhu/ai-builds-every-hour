"""Build word squares: n x n grids where row i equals column i, via prefix backtracking."""
from __future__ import annotations
from collections import defaultdict

WORDS = """ball area lead lady bear ever aero rear heat ears abet tear dare rare
star tare race care cart rate able lane bale eaves""".split()


def build_prefix_index(words: list[str]) -> dict[str, list[str]]:
    index: dict[str, list[str]] = defaultdict(list)
    for w in words:
        for i in range(len(w) + 1):
            index[w[:i]].append(w)
    return index


def word_squares(words: list[str], size: int = 4, limit: int = 5) -> list[list[str]]:
    words = [w for w in words if len(w) == size]
    index = build_prefix_index(words)
    out: list[list[str]] = []

    def go(rows: list[str]) -> None:
        if len(out) >= limit:
            return
        if len(rows) == size:
            out.append(rows[:])
            return
        k = len(rows)
        prefix = "".join(r[k] for r in rows)
        for w in index.get(prefix, []):
            rows.append(w)
            go(rows)
            rows.pop()

    for w in words:
        go([w])
    return out


if __name__ == "__main__":
    for sq in word_squares(WORDS):
        print("\n".join(sq), end="\n\n")
    print("done")
