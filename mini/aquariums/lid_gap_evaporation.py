"""Lid gap evaporation: how a partly open lid changes water loss and humidity."""


def evaporation_l_per_day(surface_cm2: float, water_c: float, room_c: float, open_fraction: float = 1.0, rh: float = 0.5) -> float:
    """Rough daily loss in litres; scales with surface, temperature gap and open lid fraction."""
    if not 0 <= open_fraction <= 1:
        raise ValueError("open_fraction must be 0..1")
    base = 0.0012 * surface_cm2 / 100 * (1 + max(water_c - room_c, 0) * 0.12) * (1 - rh)
    return base * (0.15 + 0.85 * open_fraction)  # a closed lid still leaks a little


def humidity_added_percent(l_per_day: float, room_m3: float) -> float:
    """Approx. relative-humidity rise per day if the room were sealed (1 L ~ 1 kg of vapour)."""
    return l_per_day * 1000 / room_m3 / 17.3


def best_gap(surface_cm2: float, water_c: float, room_c: float, max_l: float) -> float:
    """Largest open fraction that keeps loss under max_l per day (0 if even a closed lid loses too much)."""
    lo, hi = 0.0, 1.0
    if evaporation_l_per_day(surface_cm2, water_c, room_c, 0.0) > max_l:
        return 0.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if evaporation_l_per_day(surface_cm2, water_c, room_c, mid) > max_l:
            hi = mid
        else:
            lo = mid
    return lo


if __name__ == "__main__":
    for f in (0, 0.25, 1):
        print(f"open {f:.0%}: {evaporation_l_per_day(3600, 26, 21, f):.2f} L/day")
    print(f"open fraction for <=0.5 L/day: {best_gap(3600, 26, 21, 0.5):.2f}")
