"""Ollie physics: how high a board rises given the pop's vertical launch speed."""
import math

G = 9.81


def peak_height(v_up: float) -> float:
    """Peak height (m) of the board's center for a launch speed v_up (m/s)."""
    return v_up ** 2 / (2 * G)


def air_time(v_up: float) -> float:
    """Total time (s) from leaving the ground to landing."""
    return 2 * v_up / G


if __name__ == "__main__":
    for v in (1.5, 2.0, 2.5, 3.0):
        print(f"v={v} m/s  height={peak_height(v) * 100:5.1f} cm  air={air_time(v):.2f} s")
