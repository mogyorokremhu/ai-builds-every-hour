"""Water landing on a tent fly: volume per storm and how a steeper pitch sheds it."""
import math

def collected_litres(footprint_m2: float, rain_mm: float) -> float:
    """1 mm of rain on 1 m^2 is 1 litre."""
    return footprint_m2 * rain_mm

def sheet_length(width_m: float, pitch_deg: float) -> float:
    """Fly slope length for a ridge tent of the given floor width."""
    return (width_m / 2) / math.cos(math.radians(pitch_deg))

if __name__ == "__main__":
    print(f"{collected_litres(2.4 * 2.1, 20):.0f} L in a 20 mm storm")
    for p in (20, 35, 50):
        print(f"pitch {p}: slope {sheet_length(2.1, p):.2f} m")
