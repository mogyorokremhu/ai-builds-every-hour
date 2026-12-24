"""Seifert circles of a closed braid, and genus bound from them.

For a closed braid word on n strands with c crossings (all letters), the Seifert circles
number n, and the Seifert surface has Euler characteristic n - c, so
genus <= (c - n + 1) / 2 for a knot (connected, one boundary component).
"""


def seifert_circles(strands: int) -> int:
    return strands


def genus_bound(strands: int, word: list[int]) -> float:
    c = len(word)
    return (c - strands + 1) / 2


if __name__ == "__main__":
    for name, n, w in [("trefoil", 2, [1, 1, 1]), ("figure-eight", 3, [1, -2, 1, -2]), ("T(2,5)", 2, [1] * 5)]:
        print(f"{name}: circles={seifert_circles(n)} genus<={genus_bound(n, w):g}")
