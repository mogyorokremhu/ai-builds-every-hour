"""Seed viability decay: estimate germination of stored seed by age.

Uses a simple exponential half-life model. Usage: python seed_viability.py [years] [half_life_years]
"""
import sys

HALF_LIFE = {"onion": 1.5, "parsnip": 1.0, "pea": 3.0, "carrot": 3.0, "tomato": 5.0, "lettuce": 4.0}


def viability(initial: float, age_years: float, half_life: float) -> float:
    """Expected germination fraction after storage."""
    if half_life <= 0 or age_years < 0:
        raise ValueError("half_life must be positive and age non-negative")
    return initial * 0.5 ** (age_years / half_life)


def main(argv: list[str]) -> None:
    years = float(argv[0]) if argv else 2.0
    for crop, hl in HALF_LIFE.items():
        hl = float(argv[1]) if len(argv) > 1 else hl
        print(f"{crop:8s} {viability(0.95, years, hl):6.1%} after {years:g} years")


if __name__ == "__main__":
    main(sys.argv[1:])
