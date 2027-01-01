"""Final glide planning: height needed to reach an airfield with a safety margin."""


def height_required(distance_m: float, lift_to_drag: float, margin: float = 0.2, arrival_m: float = 300.0) -> float:
    """Height (m above the field) needed to glide distance_m, with a fractional safety margin."""
    return distance_m / lift_to_drag * (1 + margin) + arrival_m


def can_make_it(height_m: float, distance_m: float, lift_to_drag: float, margin: float = 0.2) -> bool:
    return height_m >= height_required(distance_m, lift_to_drag, margin)


def max_range_km(height_m: float, lift_to_drag: float, margin: float = 0.2, arrival_m: float = 300.0) -> float:
    usable = max(0.0, height_m - arrival_m)
    return usable * lift_to_drag / (1 + margin) / 1000


if __name__ == "__main__":
    for h in (1500, 2500):
        print(f"{h} m: range {max_range_km(h, 38):.1f} km; 40 km reachable: {can_make_it(h, 40000, 38)}")
