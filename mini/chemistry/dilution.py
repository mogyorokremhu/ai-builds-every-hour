"""Dilution and mixing calculations (C1V1 = C2V2).

    python dilution.py dilute 12 0.5 250      # stock M, target M, final mL
    python dilution.py mix 1.0 100 0.2 400    # M1 mL1 M2 mL2
"""
import sys


def dilute(stock_m: float, target_m: float, final_ml: float) -> tuple[float, float]:
    """Return (mL of stock, mL of solvent) needed."""
    if target_m > stock_m:
        raise ValueError("target concentration exceeds stock")
    v1 = target_m * final_ml / stock_m
    return v1, final_ml - v1


def mix(m1: float, v1: float, m2: float, v2: float) -> float:
    """Final molarity after mixing two solutions of the same solute (volumes additive)."""
    return (m1 * v1 + m2 * v2) / (v1 + v2)


def serial(stock_m: float, factor: float, steps: int) -> list[float]:
    return [stock_m / factor ** i for i in range(1, steps + 1)]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["dilute"] and len(a) == 4:
        s, w = dilute(*map(float, a[1:]))
        print(f"{s:.3f} mL stock + {w:.3f} mL solvent")
    elif a[:1] == ["mix"] and len(a) == 5:
        print(f"{mix(*map(float, a[1:])):.4f} M")
    else:
        print(dilute(12, 0.5, 250), mix(1, 100, 0.2, 400), serial(1.0, 10, 4))
