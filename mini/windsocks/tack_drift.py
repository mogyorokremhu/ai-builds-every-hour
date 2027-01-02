"""Sideways drift of a sock over time when the wind direction swings."""


def drift_degrees(swing_deg_per_min: float, minutes: float, damping: float = 0.6) -> float:
    """Sock heading lag in degrees: swing accumulated, reduced by damping (0..1)."""
    return swing_deg_per_min * minutes * (1 - damping)


if __name__ == "__main__":
    print(f"drift {drift_degrees(5, 10):.1f} deg")
