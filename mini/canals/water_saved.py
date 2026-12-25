"""Water used by a lock cycle, and how much a side pound (saving basin) saves."""
from __future__ import annotations


def cycle_volume(length: float, width: float, lift: float) -> float:
    """Cubic metres of water passed downstream per lock cycle."""
    return length * width * lift


def with_side_pound(length: float, width: float, lift: float, pounds: int = 1) -> float:
    """Water lost per cycle when `pounds` side ponds each reuse a share of the lift volume.

    Each pound recycles 1/(pounds+1) of the lock volume in turn.
    """
    return cycle_volume(length, width, lift) / (pounds + 1)


def main() -> None:
    base = cycle_volume(22, 4.4, 2.5)
    print(f"Plain lock: {base:.0f} m3 per cycle")
    for n in (1, 2, 3):
        v = with_side_pound(22, 4.4, 2.5, n)
        print(f"{n} side pound(s): {v:.0f} m3 per cycle ({100 * (1 - v / base):.0f}% saved)")


if __name__ == "__main__":
    main()
