"""Sauna heater sizing: kW needed for a room, with extra for glass and masonry."""
import sys


def heater_kw(length_m: float, width_m: float, height_m: float,
              glass_m2: float = 0.0, masonry_m2: float = 0.0) -> float:
    """Rule of thumb: 1 kW per m3, +1.2 m3 per m2 of glass, +1.5 m3 per m2 of stone."""
    volume = length_m * width_m * height_m
    effective = volume + 1.2 * glass_m2 + 1.5 * masonry_m2
    return round(effective, 1)


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]] or [2.0, 2.0, 2.2, 1.0, 0.0]
    a += [0.0] * (5 - len(a))
    print(f"Recommended heater: about {heater_kw(*a[:5])} kW")
