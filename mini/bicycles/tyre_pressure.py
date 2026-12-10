"""Rough tyre pressure guide from rider weight and tyre width (rule of thumb)."""

def psi(rider_kg, bike_kg, width_mm, front=False):
    load = (rider_kg + bike_kg) * (0.45 if front else 0.55)
    base = load * 2.2046 / (width_mm / 25.4) ** 1.5 * 1.1
    return round(max(20.0, min(base, 120.0)), 1)

if __name__ == "__main__":
    for w in (25, 32, 40, 50):
        print(f"{w}mm: rear {psi(75, 9, w)} psi, front {psi(75, 9, w, True)} psi")
