"""Writhe bookkeeping: how Reidemeister moves change writhe and the Kauffman-bracket normalization."""


def writhe(signs: list[int]) -> int:
    """Writhe is the sum of crossing signs (+1/-1)."""
    if any(s not in (1, -1) for s in signs):
        raise ValueError("signs must be +1 or -1")
    return sum(signs)


def after_move(w: int, move: str) -> int:
    """Writhe after a Reidemeister move (R1 adds/removes a kink of sign +/-1; R2, R3 keep it)."""
    table = {"R1+": 1, "R1-": -1, "R2": 0, "R3": 0}
    return w + table[move]


def normalization_factor(w: int) -> str:
    """Jones normalization (-A^3)^(-w), as text."""
    return f"(-A^3)^({-w})"


if __name__ == "__main__":
    w = writhe([1, 1, 1])
    print("right trefoil writhe:", w, "->", normalization_factor(w))
    for m in ("R1+", "R2", "R3", "R1-"):
        w = after_move(w, m)
        print(f"after {m}: writhe {w}")
