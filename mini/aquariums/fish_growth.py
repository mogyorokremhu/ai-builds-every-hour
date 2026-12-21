"""Fish growth: expected length of a juvenile and when it outgrows its tank."""


def length_after(start_cm: float, adult_cm: float, months: float, rate: float = 0.25) -> float:
    """Length after `months`, growing exponentially toward adult size (rate = fraction of the gap closed per month)."""
    return adult_cm - (adult_cm - start_cm) * (1 - rate) ** months


def months_to_reach(start_cm: float, adult_cm: float, target_cm: float, rate: float = 0.25) -> float:
    """Months until the fish reaches target_cm (inf if the target is above adult size)."""
    import math

    if target_cm >= adult_cm:
        return math.inf
    if target_cm <= start_cm:
        return 0.0
    return math.log((adult_cm - target_cm) / (adult_cm - start_cm)) / math.log(1 - rate)


def outgrows_tank(adult_cm: float, tank_length_cm: float) -> bool:
    """Rule of thumb: the tank should be at least 4x the adult body length."""
    return tank_length_cm < 4 * adult_cm


if __name__ == "__main__":
    for m in (0, 3, 6, 12):
        print(f"month {m:2}: {length_after(2, 12, m):.1f} cm")
    print(f"Reaches 8 cm after {months_to_reach(2, 12, 8):.1f} months")
    print("12 cm adult in a 40 cm tank is too small:", outgrows_tank(12, 40))
