"""Zipf's law check: rank vs frequency for words in a text."""
import math
import re
import sys
from collections import Counter

SAMPLE = ("the quick brown fox jumps over the lazy dog and the dog barks at the fox "
          "while the fox runs to the forest and the dog follows the fox")


def zipf_table(text: str, top: int = 10) -> list[tuple[int, str, int]]:
    words = re.findall(r"[a-z']+", text.lower())
    return [(i + 1, w, c) for i, (w, c) in enumerate(Counter(words).most_common(top))]


def slope(table: list[tuple[int, str, int]]) -> float:
    """Least-squares slope of log(freq) vs log(rank); Zipf predicts about -1."""
    xs = [math.log(r) for r, _, _ in table]
    ys = [math.log(c) for _, _, c in table]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else 0.0


if __name__ == "__main__":
    text = sys.stdin.read() if not sys.stdin.isatty() and len(sys.argv) > 1 else SAMPLE
    t = zipf_table(text)
    for r, w, c in t:
        print(f"{r:>3} {w:<10} {c:>3} {'#' * c}")
    print(f"log-log slope: {slope(t):.2f}")
