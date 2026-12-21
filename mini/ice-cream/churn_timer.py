"""Estimate churn time: newton cooling of a mix against a brine bath until it reaches draw temperature."""
import math


def churn_minutes(start_c: float = 5.0, bath_c: float = -15.0, draw_c: float = -5.0, k_per_min: float = 0.12) -> float:
    """Time for T(t) = bath + (start - bath) * exp(-k t) to reach the draw temperature."""
    return math.log((start_c - bath_c) / (draw_c - bath_c)) / k_per_min


if __name__ == "__main__":
    for bath in (-10, -15, -20):
        print(f"bath {bath:3d} C: {churn_minutes(bath_c=bath):4.1f} min")
