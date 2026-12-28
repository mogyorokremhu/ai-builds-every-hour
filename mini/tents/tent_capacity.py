"""Rough sleeping capacity from floor area (about 1.1 m^2 of floor per person incl. gear)."""
def capacity(width_m: float, length_m: float, per_person: float = 1.1) -> int:
    return int((width_m * length_m) // per_person)

if __name__ == "__main__":
    for w, l in ((1.2, 2.1), (2.1, 2.1), (3.0, 2.4)):
        print(f"{w} x {l} m -> {capacity(w, l)} people")
