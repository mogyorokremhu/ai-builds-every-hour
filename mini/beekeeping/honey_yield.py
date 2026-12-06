"""Estimate honey yield from hive count, forage days and nectar flow."""


def yield_kg(hives: int, flow_days: int, kg_per_day: float = 1.2, consumption: float = 0.4) -> float:
    """Surplus honey (kg) after the colonies feed themselves."""
    net = max(0.0, kg_per_day - consumption)
    return hives * flow_days * net


def jars(kg: float, jar_g: int = 340) -> int:
    return int(kg * 1000 // jar_g)


def main() -> None:
    print("hives flowdays   kg  jars(340g)")
    for hives in (1, 5, 10, 25):
        for days in (14, 28):
            kg = yield_kg(hives, days)
            print(f"{hives:5d} {days:8d} {kg:6.1f} {jars(kg):6d}")


if __name__ == "__main__":
    main()
