"""Mushroom substrate mix: grams of spawn and substrate for a spawn ratio.

Usage: python substrate_ratio.py [total_kg] [spawn_percent]
"""
import sys


def mix(total_g: float, spawn_pct: float) -> tuple[float, float]:
    """Return (spawn_g, substrate_g) for a total wet weight and spawn percentage."""
    if not 0 < spawn_pct < 100:
        raise ValueError("spawn percent must be between 0 and 100")
    spawn = total_g * spawn_pct / 100
    return spawn, total_g - spawn


def main() -> None:
    kg = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    pct = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    spawn, sub = mix(kg * 1000, pct)
    print(f"Total {kg:g} kg at {pct:g}% spawn:")
    print(f"  spawn     {spawn:8.0f} g")
    print(f"  substrate {sub:8.0f} g")
    for p in (5, 10, 20):
        s, _ = mix(kg * 1000, p)
        print(f"  ({p}% would be {s:.0f} g spawn)")


if __name__ == "__main__":
    main()
