"""Typebar swing: time for a typebar to hit the platen as a pendulum-like lever."""
import math


def strike_time(length_m: float = 0.09, swing_deg: float = 60.0, key_force_n: float = 1.5, mass_g: float = 4.0) -> float:
    """Approximate flight time (s): constant torque from the key linkage over a swing arc."""
    inertia = (mass_g / 1000) * length_m ** 2 / 3  # thin rod about its pivot
    torque = key_force_n * length_m * 0.4          # linkage leverage factor
    alpha = torque / inertia
    theta = math.radians(swing_deg)
    return math.sqrt(2 * theta / alpha)


if __name__ == "__main__":
    for f in (0.8, 1.5, 2.5):
        t = strike_time(key_force_n=f)
        print(f"key force {f:3.1f} N -> strike in {t * 1000:5.1f} ms")
