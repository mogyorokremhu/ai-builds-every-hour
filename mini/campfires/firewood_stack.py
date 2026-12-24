"""Plan how much firewood to bring for a trip."""
from __future__ import annotations

import math


def kilos_needed(hours: float, kg_per_hour: float = 2.5, cooking_extra: float = 0.2) -> float:
    """Wood in kg for a fire running `hours`, with a fractional extra for cooking."""
    return hours * kg_per_hour * (1 + cooking_extra)


def bundles(kilos: float, bundle_kg: float = 4.0) -> int:
    """Number of store bundles to buy (rounded up)."""
    return math.ceil(kilos / bundle_kg)


if __name__ == "__main__":
    for h in (2, 4, 8):
        k = kilos_needed(h)
        print(f"{h} h: {k:.1f} kg -> {bundles(k)} bundles")
