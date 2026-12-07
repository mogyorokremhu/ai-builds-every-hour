"""Influence line of support reaction and midspan moment for a simply supported span."""
from __future__ import annotations


def reaction_a(x: float, span: float) -> float:
    """Reaction at left support for a unit load at x."""
    return 1 - x / span


def midspan_moment(x: float, span: float) -> float:
    """Bending moment at midspan for a unit load at x."""
    half = span / 2
    return x / 2 if x <= half else (span - x) / 2


if __name__ == "__main__":
    span = 20.0
    print("   x    R_A   M_mid")
    for i in range(0, 11):
        x = span * i / 10
        print(f"{x:5.1f}  {reaction_a(x, span):5.2f}  {midspan_moment(x, span):6.2f}")
    print("max M_mid for 100 kN axle:", 100 * midspan_moment(span / 2, span), "kN*m")
