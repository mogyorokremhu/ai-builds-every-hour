"""Lace thread weight systems: convert Nm / Ne / tex / denier and estimate length per gram."""
import sys


def to_tex(value: float, system: str) -> float:
    """Convert a thread count in `system` (tex, nm, ne, denier) to tex (g per 1000 m)."""
    system = system.lower()
    if value <= 0:
        raise ValueError("value must be positive")
    if system == "tex":
        return value
    if system == "nm":
        return 1000 / value
    if system == "ne":
        return 590.54 / value
    if system == "denier":
        return value / 9
    raise ValueError(f"unknown system {system!r}")


def metres_per_gram(value: float, system: str) -> float:
    return round(1000 / to_tex(value, system), 3)


if __name__ == "__main__":
    v = float(sys.argv[1]) if len(sys.argv) > 1 else 80
    print(f"Nm {v:g} = {to_tex(v, 'nm'):.2f} tex, {metres_per_gram(v, 'nm'):.1f} m/g")
