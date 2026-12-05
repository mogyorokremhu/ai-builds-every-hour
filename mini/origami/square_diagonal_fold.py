"""Fold a square corner-to-corner: resulting triangle geometry."""
from __future__ import annotations
import math


def diagonal_fold(side: float) -> dict[str, float]:
    hyp = side * math.sqrt(2)
    return {"hypotenuse": hyp, "leg": side, "area": side * side / 2,
            "height_to_hypotenuse": side / math.sqrt(2)}


def second_diagonal_fold(side: float) -> dict[str, float]:
    """Fold the right triangle again, apex onto hypotenuse midpoint."""
    d = diagonal_fold(side)
    return {"leg": d["hypotenuse"] / 2, "area": d["area"] / 2}


if __name__ == "__main__":
    d = diagonal_fold(10)
    print(d)
    s = second_diagonal_fold(10)
    print(s)
    assert abs(d["hypotenuse"] ** 2 - 2 * d["leg"] ** 2) < 1e-9
    assert abs(s["leg"] ** 2 / 2 - s["area"]) < 1e-9
    print("ok")
