"""Fast-growing plant mass: doubling time model and when to trim."""
import math


def mass_after(start_g: float, doubling_days: float, days: float) -> float:
    return start_g * 2 ** (days / doubling_days)


def days_to_reach(start_g: float, target_g: float, doubling_days: float) -> float:
    if start_g <= 0 or target_g < start_g:
        raise ValueError("need 0 < start <= target")
    return doubling_days * math.log2(target_g / start_g)


def trim_schedule(start_g: float, doubling_days: float, max_g: float, trim_to_g: float, horizon_days: int = 60):
    """Days on which the stand exceeds `max_g` and is trimmed back to `trim_to_g`."""
    mass, days = start_g, []
    for d in range(1, horizon_days + 1):
        mass *= 2 ** (1 / doubling_days)
        if mass > max_g:
            days.append(d)
            mass = trim_to_g
    return days


if __name__ == "__main__":
    print(f"50 g duckweed-like stand, 3-day doubling: {mass_after(50, 3, 9):.0f} g after 9 days")
    print(f"Days from 20 g to 200 g at 7-day doubling: {days_to_reach(20, 200, 7):.1f}")
    print("Trim days:", trim_schedule(40, 5, 160, 40, 40))
