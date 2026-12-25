"""Tower-crane load chart: allowed lifting capacity falls with radius."""
import argparse


def capacity(radius: float, max_load: float = 8000.0, tip_load: float = 1800.0,
             max_radius: float = 60.0, flat_radius: float = 15.0) -> float:
    """Capacity (kg) at a radius: flat out to flat_radius, then linear drop to tip_load."""
    if radius < 0 or radius > max_radius:
        raise ValueError("radius outside jib")
    if radius <= flat_radius:
        return max_load
    frac = (radius - flat_radius) / (max_radius - flat_radius)
    return max_load - frac * (max_load - tip_load)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--step", type=float, default=5.0)
    a = p.parse_args()
    r = 0.0
    while r <= 60.0:
        print(f"{r:5.1f} m  {capacity(r):7.0f} kg")
        r += a.step


if __name__ == "__main__":
    main()
