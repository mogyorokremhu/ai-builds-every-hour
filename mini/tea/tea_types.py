"""Quick lookup of the six tea families with oxidation level and flavour notes."""
TYPES = {
    "white": (5, "light, honeyed, floral"),
    "green": (0, "grassy, vegetal, fresh"),
    "yellow": (10, "mellow, smooth, slightly sweet"),
    "oolong": (50, "floral to roasted, creamy"),
    "black": (100, "malty, robust, fruity"),
    "dark": (100, "earthy, aged, woody (post-fermented)"),
}


def describe(name: str) -> str:
    ox, notes = TYPES[name]
    return f"{name:7} oxidation ~{ox:3}%  {notes}"


def main() -> None:
    for name in TYPES:
        print(describe(name))


if __name__ == "__main__":
    main()
