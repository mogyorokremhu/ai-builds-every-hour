"""Rough leeway (sideways drift) of a paddler in a crosswind: about 2-4% of wind speed for a loaded kayak."""
import sys

def drift_km(wind_kmh: float, hours: float, leeway: float = 0.03) -> float:
    return wind_kmh * leeway * hours

if __name__ == "__main__":
    wind = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
    hours = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    for lw in (0.02, 0.03, 0.04):
        print(f"leeway {lw:.0%}: {drift_km(wind, hours, lw):.2f} km sideways in {hours:g} h at {wind:g} km/h")
