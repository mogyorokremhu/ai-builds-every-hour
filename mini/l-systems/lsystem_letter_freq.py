"""Letter frequencies per generation of an L-system, and how fast they converge to fixed proportions."""
from collections import Counter

RULES = {"A": "AB", "B": "A"}  # Fibonacci word


def expand(axiom: str, rules: dict, n: int) -> str:
    for _ in range(n):
        axiom = "".join(rules.get(c, c) for c in axiom)
    return axiom


def freqs(s: str) -> dict:
    c = Counter(s)
    return {k: v / len(s) for k, v in sorted(c.items())}


if __name__ == "__main__":
    prev = None
    for n in range(1, 16):
        f = freqs(expand("A", RULES, n))
        drift = abs(f["A"] - prev) if prev is not None else float("nan")
        print(f"gen {n:2d}  A={f['A']:.5f}  B={f['B']:.5f}  drift={drift:.6f}")
        prev = f["A"]
    print("limit A = 1/phi =", (5 ** 0.5 - 1) / 2)
