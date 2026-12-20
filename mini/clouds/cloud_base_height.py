"""Estimate cumulus cloud base height from surface temperature and dew point."""
import sys


def base_height_m(temp_c: float, dew_c: float) -> float:
    """Spread rule: base ~ 125 m per degree of temperature/dew-point spread."""
    if dew_c > temp_c:
        raise ValueError("dew point cannot exceed temperature")
    return 125.0 * (temp_c - dew_c)


def main() -> None:
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 24.0
    d = float(sys.argv[2]) if len(sys.argv) > 2 else 12.0
    h = base_height_m(t, d)
    print(f"T={t} C, dew point={d} C -> cloud base about {h:.0f} m ({h * 3.281:.0f} ft)")


if __name__ == "__main__":
    main()
