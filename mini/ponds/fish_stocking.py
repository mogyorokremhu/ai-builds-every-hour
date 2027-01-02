"""How many fish a pond can carry, using the inch-per-square-foot style rule in metric."""


def max_fish_length_cm(surface_area_m2: float, volume_l: float, filtered: bool = True) -> float:
    """Total adult fish length allowed: 10 cm per 0.1 m2 of surface, capped by 1 cm per 10 L."""
    by_surface = surface_area_m2 * 100
    by_volume = volume_l / 10
    total = min(by_surface, by_volume)
    return total if filtered else total * 0.5


def koi_count(total_cm: float, adult_cm: float = 60) -> int:
    return int(total_cm // adult_cm)


def goldfish_count(total_cm: float, adult_cm: float = 20) -> int:
    return int(total_cm // adult_cm)


if __name__ == "__main__":
    for filtered in (True, False):
        total = max_fish_length_cm(6, 4000, filtered)
        print(f"filtered={filtered}: {total:.0f} cm -> {koi_count(total)} koi or {goldfish_count(total)} goldfish")
