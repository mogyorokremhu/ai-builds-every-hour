"""Beaufort wind scale: speed (m/s) <-> force number and description."""
import bisect

# Upper bounds (m/s) of forces 0..11; anything above is force 12.
UPPER = [0.5, 1.5, 3.3, 5.4, 7.9, 10.7, 13.8, 17.1, 20.7, 24.4, 28.4, 32.6]
NAMES = ["calm", "light air", "light breeze", "gentle breeze", "moderate breeze",
         "fresh breeze", "strong breeze", "near gale", "gale", "strong gale",
         "storm", "violent storm", "hurricane force"]


def force(speed_ms: float) -> int:
    return bisect.bisect_right(UPPER, speed_ms)


def describe(speed_ms: float) -> str:
    return NAMES[force(speed_ms)]


def approx_speed(n: int) -> float:
    """Empirical v = 0.836 * B**1.5 m/s."""
    return 0.836 * n ** 1.5


if __name__ == "__main__":
    assert force(0) == 0 and force(0.4) == 0
    assert force(5.0) == 3 and describe(5.0) == "gentle breeze"
    assert force(40) == 12
    assert abs(approx_speed(4) - 6.688) < 1e-3
    for v in (0, 2, 6, 12, 25, 35):
        print(f"{v:>4} m/s -> force {force(v):>2} ({describe(v)})")
    print("ok")
