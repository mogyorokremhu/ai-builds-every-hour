"""Queen marking colour by year (international code) and a supersede-risk hint."""
COLORS = {1: "white", 2: "yellow", 3: "red", 4: "green", 5: "blue", 0: "blue"}


def colour(year: int) -> str:
    return COLORS[year % 5]


def advice(birth_year: int, this_year: int) -> str:
    age = this_year - birth_year
    if age <= 1:
        return "young, prime layer"
    if age == 2:
        return "still good, watch brood pattern"
    return "consider requeening"


def main() -> None:
    for y in (2021, 2023, 2025, 2026):
        print(y, colour(y), "->", advice(y, 2026))


if __name__ == "__main__":
    main()
