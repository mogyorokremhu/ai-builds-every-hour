"""Launch speed of a slingshot from band stretch (elastic energy -> kinetic)."""
import math


def launch_speed(k: float, stretch: float, mass: float, efficiency: float = 0.8) -> float:
    """k in N/m, stretch in m, mass in kg. Returns m/s."""
    return math.sqrt(2 * efficiency * 0.5 * k * stretch ** 2 / mass)


if __name__ == "__main__":
    for s in (0.1, 0.2, 0.3):
        print(f"stretch {s:.1f} m -> {launch_speed(300, s, 0.02):.1f} m/s")
