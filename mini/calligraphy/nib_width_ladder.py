"""Pen-width ladder: stack nib-width squares to size letters (x-height in nib widths)."""
import sys

HANDS = {"foundational": 4.0, "italic": 5.0, "uncial": 4.0, "gothic": 5.0, "copperplate": 5.0}


def ladder(nib_mm: float, hand: str = "foundational") -> list[tuple[int, float]]:
    """Return (row, mm height) for each nib-width step up to the hand's x-height."""
    steps = int(HANDS[hand])
    return [(i, round(i * nib_mm, 2)) for i in range(1, steps + 1)]


if __name__ == "__main__":
    nib = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    for hand in HANDS:
        print(hand, " ".join(f"{h}mm" for _, h in ladder(nib, hand)))
