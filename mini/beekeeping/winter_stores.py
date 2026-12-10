"""Estimate whether a colony has enough honey to survive winter."""


def needed_kg(cold_days: int, kg_per_day: float = 0.25, spring_buffer: float = 4.0) -> float:
    """Honey needed: daily consumption through the cold season plus a spring buffer."""
    return cold_days * kg_per_day + spring_buffer


def check(stores_kg: float, cold_days: int) -> str:
    need = needed_kg(cold_days)
    gap = stores_kg - need
    if gap >= 0:
        return f"{stores_kg:.1f} kg OK (need {need:.1f}, spare {gap:.1f})"
    return f"{stores_kg:.1f} kg SHORT by {-gap:.1f} kg: feed about {-gap * 1.5:.1f} kg of 2:1 syrup"


def main() -> None:
    for kg in (20, 14, 9):
        print(check(kg, cold_days=90))


if __name__ == "__main__":
    main()
