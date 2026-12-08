"""Newton's-law estimate of how long tea takes to cool to a drinking temperature."""
import math


def minutes_to_cool(start_c: float, target_c: float, room_c: float = 20.0, k: float = 0.04) -> float:
    """Time in minutes for a cup to drop from start_c to target_c (k = cooling rate per minute)."""
    if target_c <= room_c or start_c <= target_c:
        raise ValueError("need room < target < start")
    return math.log((start_c - room_c) / (target_c - room_c)) / k


def main() -> None:
    for start in (100, 90, 80, 70):
        print(f"{start} C -> 60 C: {minutes_to_cool(start, 60):5.1f} min")


if __name__ == "__main__":
    main()
