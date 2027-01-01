"""Round-trip delay of an echo from a reflecting wall, given temperature."""
import sys


def speed_of_sound(temp_c: float = 20.0) -> float:
    """Approximate speed of sound in air (m/s)."""
    return 331.3 + 0.606 * temp_c


def echo_delay(distance_m: float, temp_c: float = 20.0) -> float:
    """Seconds until you hear your own shout back from a wall distance_m away."""
    return 2 * distance_m / speed_of_sound(temp_c)


def min_distinct_distance(temp_c: float = 20.0, gap_s: float = 0.1) -> float:
    """Closest wall for which the echo is heard as separate (gap ~0.1 s)."""
    return speed_of_sound(temp_c) * gap_s / 2


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 85.0
    print(f"wall at {d} m: echo after {echo_delay(d):.3f} s")
    print(f"minimum distinct distance at 20C: {min_distinct_distance():.1f} m")
