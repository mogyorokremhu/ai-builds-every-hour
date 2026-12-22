"""Check landing fuel reserve against a safe minimum.

Usage: python fuel_reserve.py [tank_kg] [used_kg] [burn_kg_per_hour]
"""
import sys


def reserve_report(tank: float, used: float, rate: float, min_minutes: float = 30.0) -> str:
    left = tank - used
    minutes = left / rate * 60 if rate > 0 else float("inf")
    status = "OK" if minutes >= min_minutes else "LAND NOW"
    return f"{left:.1f} kg left = {minutes:.0f} min at {rate} kg/h (min {min_minutes:.0f}) -> {status}"


def main() -> None:
    tank = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    used = float(sys.argv[2]) if len(sys.argv) > 2 else 38.0
    rate = float(sys.argv[3]) if len(sys.argv) > 3 else 45.0
    print(reserve_report(tank, used, rate))
    print(reserve_report(tank, used + 12, rate))


if __name__ == "__main__":
    main()
