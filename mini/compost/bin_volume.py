"""Compost bin sizing: volume needed from household waste and final yield."""


def bin_volume_litres(kitchen_kg_week: float, garden_kg_week: float, weeks: int = 12,
                      density_kg_l: float = 0.35) -> float:
    """Litres of bin to hold `weeks` of input at a loose-fill density."""
    return (kitchen_kg_week + garden_kg_week) * weeks / density_kg_l


def finished_compost_litres(input_kg: float, shrink: float = 0.5, density_kg_l: float = 0.6) -> float:
    """Finished compost volume: piles lose about half their mass to CO2 and water."""
    return input_kg * (1 - shrink) / density_kg_l


def cube_side_cm(litres: float) -> float:
    """Side of a cubic bin for a volume."""
    return (litres * 1000) ** (1 / 3)


if __name__ == "__main__":
    v = bin_volume_litres(3, 5)
    print(f"bin: {v:.0f} L (cube side {cube_side_cm(v):.0f} cm)")
    print(f"yield from 96 kg: {finished_compost_litres(96):.0f} L")
