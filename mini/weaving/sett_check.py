"""Sett (ends per cm) check: does a yarn suit a plain/twill/satin weave? (wraps-per-cm rule)

Usage: python sett_check.py [wpcm]
"""
import sys

FACTORS = {"plain": 0.5, "twill": 0.65, "satin": 0.8}  # fraction of wraps per cm


def setts(wraps_per_cm: float) -> dict[str, float]:
    """Suggested ends per cm for each weave structure."""
    return {k: round(wraps_per_cm * f, 1) for k, f in FACTORS.items()}


def main() -> None:
    wpcm = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    for k, v in setts(wpcm).items():
        print(f"{k:6s} {v} ends/cm")


if __name__ == "__main__":
    main()
