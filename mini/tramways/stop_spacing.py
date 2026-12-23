"""Door-to-door travel time vs stop spacing (walk + wait + ride).  Usage: python stop_spacing.py"""


def trip_time(spacing_m: float, trip_km: float = 5.0, speed_kmh: float = 20.0, dwell_s: float = 25.0,
              headway_min: float = 8.0, walk_kmh: float = 4.8) -> float:
    """Minutes: walk to stop (avg spacing/4) twice, wait H/2, ride with dwell at every stop."""
    walk = 2 * (spacing_m / 4) / 1000 / walk_kmh * 60
    stops = trip_km * 1000 / spacing_m
    ride = trip_km / speed_kmh * 60 + stops * dwell_s / 60
    return walk + headway_min / 2 + ride


if __name__ == "__main__":
    best = min(range(200, 1201, 100), key=trip_time)
    for s in range(200, 1201, 100):
        print(f"{s:5d} m  {trip_time(s):5.1f} min" + ("  <- best" if s == best else ""))
