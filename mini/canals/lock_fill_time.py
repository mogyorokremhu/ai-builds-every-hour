"""Time to fill a canal lock through sluice gates (Torricelli flow, falling head)."""
from __future__ import annotations

import math

G = 9.81


def fill_time(length: float, width: float, lift: float, gate_area: float, cd: float = 0.6) -> float:
    """Seconds to raise the water `lift` m in a chamber of `length` x `width` m via gates of `gate_area` m2.

    Head across the gates falls from `lift` to 0: t = 2*A*sqrt(H) / (cd*a*sqrt(2g)).
    """
    area = length * width
    return 2 * area * math.sqrt(lift) / (cd * gate_area * math.sqrt(2 * G))


def main() -> None:
    t = fill_time(22.0, 4.4, 2.5, 0.5)
    print(f"Narrowboat lock (22 x 4.4 m, 2.5 m lift): {t / 60:.1f} minutes to fill")
    t = fill_time(110.0, 12.0, 8.0, 4.0)
    print(f"Ship lock (110 x 12 m, 8 m lift): {t / 60:.1f} minutes to fill")


if __name__ == "__main__":
    main()
