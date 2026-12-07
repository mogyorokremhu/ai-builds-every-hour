"""Plan a passage through a tidal gate: net speed with a fair or foul stream."""
import math
import sys


def net_speed(boat_kn: float, stream_kn: float, angle_deg: float = 0.0) -> float:
    """Speed over ground; angle is between course and stream direction (0 = fair)."""
    a = math.radians(angle_deg)
    return boat_kn + stream_kn * math.cos(a)


def passage_hours(distance_nm: float, boat_kn: float, streams: list[float]) -> float:
    """Hours to cover distance with one stream rate (kn, +fair/-foul) per hour of tide."""
    done, hours = 0.0, 0.0
    for s in streams:
        sog = boat_kn + s
        if sog <= 0:
            hours += 1
            continue
        if done + sog >= distance_nm:
            return hours + (distance_nm - done) / sog
        done += sog
        hours += 1
    sog = boat_kn + (streams[-1] if streams else 0)
    if sog <= 0:
        return math.inf
    return hours + (distance_nm - done) / sog


def main(argv: list[str]) -> None:
    dist = float(argv[0]) if argv else 20.0
    boat = float(argv[1]) if len(argv) > 1 else 5.0
    tide = [2.0, 2.5, 1.5, 0.0, -1.5, -2.5, -2.0, -1.0]
    print(f"{dist:g} nm at {boat:g} kn; stream per hour: {tide}")
    for start in range(len(tide)):
        h = passage_hours(dist, boat, tide[start:] + tide[:start])
        print(f"depart hour {start}: {h:5.2f} h")


if __name__ == "__main__":
    main(sys.argv[1:])
