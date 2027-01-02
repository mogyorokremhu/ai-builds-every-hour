"""Sideways landing drift of a boomerang circuit in a steady crosswind."""


def drift(wind_ms: float, circuit_time_s: float, effectiveness: float = 0.5) -> float:
    """Metres drifted downwind; the lightweight airframe follows only part of the wind."""
    return wind_ms * circuit_time_s * effectiveness


if __name__ == "__main__":
    for w in (0, 2, 5):
        print(f"wind {w} m/s, 6 s circuit -> drift {drift(w, 6):.1f} m")
