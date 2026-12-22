"""Planetary (epicyclic) gearset ratios for the three classic holds."""
from __future__ import annotations


def check(sun: int, ring: int) -> int:
    """Planet teeth from geometry: ring = sun + 2*planet."""
    if (ring - sun) % 2 or ring <= sun:
        raise ValueError("ring - sun must be a positive even number")
    return (ring - sun) // 2


def ratios(sun: int, ring: int) -> dict[str, float]:
    """Input/output ratios (input turns per output turn)."""
    check(sun, ring)
    return {
        "sun in, carrier out (ring fixed)": 1 + ring / sun,
        "ring in, carrier out (sun fixed)": 1 + sun / ring,
        "sun in, ring out (carrier fixed)": -ring / sun,
    }


if __name__ == "__main__":
    sun, ring = 24, 72
    print(f"sun={sun} ring={ring} planet={check(sun, ring)}")
    for name, r in ratios(sun, ring).items():
        print(f"  {name}: {r:.3f}:1")
