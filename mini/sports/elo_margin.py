"""Margin-of-victory Elo: bigger wins move ratings more, with a log damper against blowouts."""
import math


def expected(ra: float, rb: float) -> float:
    return 1 / (1 + 10 ** ((rb - ra) / 400))


def update(ra: float, rb: float, goals_a: int, goals_b: int, k: float = 20.0) -> tuple[float, float]:
    """Return new ratings; the multiplier is ln(|margin|+1), damped by rating gap (FiveThirtyEight style)."""
    diff = goals_a - goals_b
    score = 1.0 if diff > 0 else 0.5 if diff == 0 else 0.0
    winner_gap = (ra - rb) if diff > 0 else (rb - ra)
    mult = math.log(abs(diff) + 1) * 2.2 / (winner_gap * 0.001 + 2.2) if diff else 1.0
    delta = k * mult * (score - expected(ra, rb))
    return ra + delta, rb - delta


def main() -> None:
    a = b = 1500.0
    for ga, gb in [(1, 0), (4, 0), (2, 2), (0, 3), (5, 1)]:
        a, b = update(a, b, ga, gb)
        print(f"{ga}-{gb}: A {a:7.1f}  B {b:7.1f}")


if __name__ == "__main__":
    main()
