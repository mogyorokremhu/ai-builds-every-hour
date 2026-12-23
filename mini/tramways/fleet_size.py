"""How many trams a line needs.  Usage: python fleet_size.py [route_km] [speed_kmh] [dwell_s] [stops] [headway_min]"""
import math
import sys


def fleet_needed(route_km: float, speed_kmh: float, dwell_s: float, stops: int, headway_min: float,
                 layover_min: float = 6.0) -> int:
    """Trams needed = round-trip time / headway, rounded up."""
    run = 2 * route_km / speed_kmh * 60
    dwell = 2 * stops * dwell_s / 60
    return math.ceil((run + dwell + layover_min) / headway_min)


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    args = a + [8.0, 18.0, 25.0, 14, 8.0][len(a):]
    print("trams needed:", fleet_needed(args[0], args[1], args[2], int(args[3]), args[4]))
