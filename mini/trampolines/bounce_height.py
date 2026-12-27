"""Bounce heights of a ball on a trampoline with a coefficient of restitution."""
import math

def bounce_heights(drop: float, e: float, n: int = 6) -> list[float]:
    """Peak height after each bounce: h_k = drop * e^(2k)."""
    return [drop * e ** (2 * k) for k in range(1, n + 1)]

def bounces_until_below(drop: float, e: float, floor: float = 0.01) -> int:
    """Number of bounces until the peak is below `floor` metres."""
    return math.ceil(math.log(floor / drop) / (2 * math.log(e)))

if __name__ == "__main__":
    for e in (0.6, 0.8, 0.9):
        print(f"e={e}:", [round(h, 3) for h in bounce_heights(2.0, e)], "->", bounces_until_below(2.0, e), "bounces")
