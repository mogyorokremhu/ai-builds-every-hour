"""Split a bill with tip fairly, rounding up so the table never comes up short."""
import math


def split(bill: float, tip_pct: float, people: int) -> tuple[float, float]:
    """Return (per-person share rounded up to the cent, total collected)."""
    total = bill * (1 + tip_pct / 100)
    share = math.ceil(total / people * 100) / 100
    return share, round(share * people, 2)


if __name__ == "__main__":
    for tip in (10, 15, 20):
        share, collected = split(87.45, tip, 4)
        print(f"{tip:>2}% tip: each pays {share:.2f}, collected {collected:.2f}")
