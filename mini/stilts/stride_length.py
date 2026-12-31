"""Stride length gained from stilt height, treating each leg as a pendulum-like inverted arc."""
import math


def stride(leg_m: float, stilt_m: float, swing_deg: float = 30.0) -> float:
    """Stride (m) for total leg length leg+stilt swinging through swing_deg."""
    return 2 * (leg_m + stilt_m) * math.sin(math.radians(swing_deg) / 2)


def speed(stride_m: float, steps_per_s: float) -> float:
    return stride_m * steps_per_s


if __name__ == "__main__":
    for s in (0.0, 0.5, 1.0, 1.5):
        st = stride(0.9, s)
        print(f"stilts {s:.1f} m: stride {st:.2f} m, speed at 1.4 steps/s = {speed(st, 1.4):.2f} m/s")
