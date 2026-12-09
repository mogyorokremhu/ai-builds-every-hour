"""Cave air: CO2 build-up in a dead-end chamber from breathing cavers (simple mixing model).

Run: python cave_air.py
"""


def co2_ppm(minutes: int, people: int, volume_m3: float, vent_per_min: float = 0.01) -> float:
    """Each person exhales ~0.0003 m3 CO2/min at rest-to-working effort; vent_per_min is the air-exchange fraction."""
    ppm = 420.0
    for _ in range(minutes):
        ppm += people * 0.0003 / volume_m3 * 1e6
        ppm -= (ppm - 420.0) * vent_per_min
    return ppm


if __name__ == "__main__":
    for n in (2, 6, 12):
        print(f"{n:2d} cavers, 200 m3 chamber, 2 h: {co2_ppm(120, n, 200):7.0f} ppm", "(headache zone)" if co2_ppm(120, n, 200) > 5000 else "")
