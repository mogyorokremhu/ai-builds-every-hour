"""Smoker planning: burn time per fuel type and fuel needed for an apiary visit."""

BURN_MIN = {"pine needles": 25, "burlap": 40, "wood pellets": 60, "dried herbs": 20}


def fills_needed(fuel: str, visit_min: int) -> int:
    return -(-visit_min // BURN_MIN[fuel])  # ceiling division


def main() -> None:
    visit = 90
    for fuel, m in BURN_MIN.items():
        print(f"{fuel:13s} burns {m:2d} min -> {fills_needed(fuel, visit)} fills for a {visit} min visit")


if __name__ == "__main__":
    main()
