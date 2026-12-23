"""Kite reel-in: line tension while winding a kite down at a constant rate."""
import math


def tension(lift_n: float, drag_n: float, weight_n: float, angle_deg: float, reel_ms: float, k: float = 0.4) -> float:
    """Line tension (N): steady-flight tension plus an extra term proportional to the reel-in speed."""
    a = math.radians(angle_deg)
    base = math.hypot(lift_n - weight_n * math.cos(a), drag_n + weight_n * math.sin(a))
    return base + k * reel_ms


if __name__ == "__main__":
    for reel in (0, 1, 2, 4):
        print(f"reel {reel} m/s -> tension {tension(8, 5, 0.5, 40, reel):5.2f} N")
