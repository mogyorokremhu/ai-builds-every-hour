"""Find the orifice diameter that makes an hourglass run for a target time (bisection)."""
from flow_time import empty_time


def orifice_for(minutes: float, mass_kg: float, lo: float = 0.0008, hi: float = 0.02) -> float:
    target = minutes * 60
    for _ in range(60):
        mid = (lo + hi) / 2
        if empty_time(mass_kg, mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


if __name__ == "__main__":
    for mins in (1, 3, 5, 15):
        print(f"{mins:>2} min with 100 g: {orifice_for(mins, 0.1)*1000:.2f} mm")
