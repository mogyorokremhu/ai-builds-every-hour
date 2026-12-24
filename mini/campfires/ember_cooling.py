"""Newton cooling of ash and embers: when is a fire cold enough to leave?"""
from __future__ import annotations

import math


def temp_after(t0: float, minutes: float, ambient: float = 15.0, k: float = 0.03) -> float:
    """Temperature in C after `minutes` of cooling (k per minute)."""
    return ambient + (t0 - ambient) * math.exp(-k * minutes)


def minutes_until(t0: float, target: float = 40.0, ambient: float = 15.0, k: float = 0.03) -> float:
    """Minutes until embers drop to `target` C (cool enough to touch)."""
    return math.log((t0 - ambient) / (target - ambient)) / k


if __name__ == "__main__":
    for t in (300, 600):
        print(f"{t} C embers: {minutes_until(t):.0f} min to reach 40 C (drown and stir to speed up)")
