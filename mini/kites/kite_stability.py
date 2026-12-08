"""Kite stability: bridle angle vs tail drag, simple restoring moment estimate."""
import math


def restoring_moment(tail_len: float, tail_mass: float, pitch_deg: float) -> float:
    """Gravity restoring moment (N*m) of a tail hanging at a pitch angle."""
    return tail_mass * 9.81 * tail_len * math.sin(math.radians(pitch_deg))


if __name__ == "__main__":
    for L in (0.5, 1.0, 2.0):
        print(f"tail {L} m:", [round(restoring_moment(L, 0.02, p), 3) for p in (5, 10, 20)])
