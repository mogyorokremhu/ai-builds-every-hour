"""Bioload index: how loaded a tank is, from fish body length and filter capacity."""


def fish_load(lengths_cm: list[float]) -> float:
    """Relative load: waste scales roughly with body length cubed (mass)."""
    return sum((n / 10) ** 3 for n in lengths_cm)


def filter_capacity(volume_l: float, turnover_per_h: float) -> float:
    """Capacity units: turnover-weighted volume, scaled to a 100 L / 5x tank = 1.0."""
    return volume_l * turnover_per_h / 500


def bioload_index(lengths_cm: list[float], volume_l: float, turnover_per_h: float = 5) -> float:
    """Load divided by capacity; above 1.0 the tank is overstocked."""
    return fish_load(lengths_cm) / filter_capacity(volume_l, turnover_per_h)


if __name__ == "__main__":
    fish = [4, 4, 4, 4, 4, 4, 8, 12]
    for vol in (60, 100, 200):
        idx = bioload_index(fish, vol)
        print(f"{vol:>4} L: index {idx:5.2f}  {'OVERSTOCKED' if idx > 1 else 'ok'}")
