"""Convert between knots, m/s, km/h, mph and nautical-mile distances."""
import sys

FACTORS_MS = {"kn": 0.514444, "ms": 1.0, "kmh": 1 / 3.6, "mph": 0.44704}


def convert(value: float, src: str, dst: str) -> float:
    """Convert a speed between kn, ms, kmh and mph."""
    return value * FACTORS_MS[src] / FACTORS_MS[dst]


def eta_hours(distance_nm: float, speed_kn: float) -> float:
    """Hours to sail distance_nm at speed_kn."""
    if speed_kn <= 0:
        raise ValueError("speed must be positive")
    return distance_nm / speed_kn


def main(argv: list[str]) -> None:
    values = [float(a) for a in argv] or [4.0, 6.0, 8.0, 12.0]
    print(f"{'kn':>6} {'m/s':>7} {'km/h':>7} {'mph':>7}")
    for v in values:
        print(f"{v:6.1f} {convert(v, 'kn', 'ms'):7.2f} {convert(v, 'kn', 'kmh'):7.2f} "
              f"{convert(v, 'kn', 'mph'):7.2f}")
    h = eta_hours(60, values[0])
    print(f"60 nm at {values[0]:g} kn takes {int(h)} h {round((h % 1) * 60)} min")


if __name__ == "__main__":
    main(sys.argv[1:])
