"""Plan upwind tacks: VMG, layline distance and time to a windward mark."""
import math
import sys


def vmg_upwind(boat_speed: float, tack_angle_deg: float) -> float:
    """Velocity made good toward the wind for a given angle off the wind."""
    return boat_speed * math.cos(math.radians(tack_angle_deg))


def best_angle(polar, lo: int = 25, hi: int = 70) -> tuple[int, float]:
    """Search integer angles for the best VMG; polar(angle) -> boat speed."""
    best = max(range(lo, hi + 1), key=lambda a: vmg_upwind(polar(a), a))
    return best, vmg_upwind(polar(best), best)


def toy_polar(angle_deg: float, wind_kn: float = 12.0) -> float:
    """Crude polar: speed rises with angle, saturating near 0.45 * wind."""
    a = math.radians(angle_deg)
    return 0.45 * wind_kn * (1 - math.exp(-a * 3.0))


def plan(distance_nm: float, wind_kn: float = 12.0) -> dict:
    ang, vmg = best_angle(lambda a: toy_polar(a, wind_kn))
    sail_nm = distance_nm / math.cos(math.radians(ang))
    return {"angle": ang, "vmg": vmg, "sailed_nm": sail_nm,
            "hours": distance_nm / vmg}


def main(argv: list[str]) -> None:
    dist = float(argv[0]) if argv else 6.0
    wind = float(argv[1]) if len(argv) > 1 else 12.0
    p = plan(dist, wind)
    print(f"Mark {dist} nm upwind, wind {wind} kn")
    print(f"Best tacking angle {p['angle']} deg, VMG {p['vmg']:.2f} kn")
    print(f"Distance sailed {p['sailed_nm']:.2f} nm, time {p['hours']:.2f} h")


if __name__ == "__main__":
    main(sys.argv[1:])
