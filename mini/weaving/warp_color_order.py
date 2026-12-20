"""Expand a warp colour stripe sequence like 'R4 W2 B4' into per-end colours and count yarn per colour."""
import re
from collections import Counter


def expand(spec: str) -> list[str]:
    ends = []
    for colour, n in re.findall(r"([A-Za-z]+)(\d+)", spec):
        ends += [colour] * int(n)
    return ends


def yarn_by_colour(spec: str, repeats: int, warp_length_m: float) -> dict[str, float]:
    counts = Counter(expand(spec))
    return {c: n * repeats * warp_length_m for c, n in counts.items()}


if __name__ == "__main__":
    print(yarn_by_colour("R4 W2 B4", repeats=10, warp_length_m=3.0))
