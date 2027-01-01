"""Closed terrarium humidity: evaporation by day, condensation by night."""
import math


def humidity(hour: float, mean: float = 75.0, swing: float = 12.0) -> float:
    """Relative humidity % at an hour of day; peaks near 04:00 when the glass is coolest."""
    return mean + swing * math.cos(2 * math.pi * (hour - 4) / 24)


def dew_hours(threshold: float = 85.0) -> list:
    """Hours of the day on which humidity exceeds the condensation threshold."""
    return [h for h in range(24) if humidity(h) > threshold]


if __name__ == "__main__":
    for h in range(0, 24, 3):
        print(f"{h:02d}:00  {humidity(h):5.1f}%  " + "#" * int(humidity(h) / 4))
    print("condensing hours:", dew_hours())
