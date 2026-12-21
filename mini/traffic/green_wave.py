"""Green wave: offset between consecutive signals so a platoon meets green lights.

Usage: python green_wave.py [speed_kmh] [spacing_m ...]
"""
import sys


def offsets(spacings_m: list[float], speed_kmh: float, cycle_s: float) -> list[float]:
    """Signal offsets (s, modulo cycle) so a vehicle at `speed_kmh` hits each green start."""
    v = speed_kmh / 3.6
    out, t = [0.0], 0.0
    for d in spacings_m:
        t += d / v
        out.append(t % cycle_s)
    return out


def main() -> None:
    speed = float(sys.argv[1]) if len(sys.argv) > 1 else 50.0
    spacings = [float(a) for a in sys.argv[2:]] or [300, 450, 250, 400]
    cycle = 60.0
    print(f"speed {speed} km/h, cycle {cycle:.0f} s")
    for i, o in enumerate(offsets(spacings, speed, cycle)):
        print(f"signal {i}: offset {o:5.1f} s")
    for d in spacings:
        print(f"{d:5.0f} m gap -> {d / (speed / 3.6):5.1f} s travel")


if __name__ == "__main__":
    main()
