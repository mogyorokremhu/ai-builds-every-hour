"""Train braking distance and stopping time from speed, deceleration and reaction delay."""


def braking(speed_kmh: float, decel: float = 0.7, delay_s: float = 3.0, gradient_permille: float = 0.0):
    """Return (distance_m, time_s). Downhill gradient (positive permille) reduces effective deceleration."""
    v = speed_kmh / 3.6
    a = decel - 9.81 * gradient_permille / 1000.0
    if a <= 0:
        raise ValueError("train cannot stop on this gradient with this braking rate")
    dist = v * delay_s + v * v / (2 * a)
    return dist, delay_s + v / a


if __name__ == "__main__":
    for kmh in (40, 80, 120, 160, 200):
        d, t = braking(kmh)
        d2, _ = braking(kmh, gradient_permille=25)
        print(f"{kmh:3d} km/h: {d:7.0f} m in {t:5.1f} s (on a 25 permille downgrade: {d2:7.0f} m)")
