"""Scoopability: serving temperature by fat/sugar level and warm-up time from the freezer."""
import math


def scoop_temp(fat_pct: float, sugar_pct: float) -> float:
    """Ideal serving temperature in C; richer mixes serve slightly warmer, sweeter mixes colder."""
    return -14.0 + 0.1 * (fat_pct - 10) - 0.15 * (sugar_pct - 16)


def warmup_minutes(start_c: float, target_c: float, room_c: float = 21.0, k_per_min: float = 0.04) -> float:
    """Minutes on the counter for a tub to warm from start to target (newton warming)."""
    return math.log((room_c - start_c) / (room_c - target_c)) / k_per_min


if __name__ == "__main__":
    t = scoop_temp(12, 17)
    print(f"serve at {t:.1f} C; warm-up from -20: {warmup_minutes(-20, t):.1f} min")
