"""Scalloped lace edging: how many scallops fit a hem and the exact scallop width."""
import sys


def scallops(hem_cm: float, target_cm: float = 4.0) -> tuple[int, float]:
    """Return (count, exact width) so scallops fill the hem with no partial one."""
    if hem_cm <= 0 or target_cm <= 0:
        raise ValueError("lengths must be positive")
    count = max(1, round(hem_cm / target_cm))
    return count, round(hem_cm / count, 3)


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 150
    n, w = scallops(h)
    print(f"{n} scallops of {w} cm")
