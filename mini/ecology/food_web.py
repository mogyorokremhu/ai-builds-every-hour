"""Food web: trophic levels and energy transfer (10% rule) from a predator map."""

WEB = {  # eater -> things it eats
    "grass": [], "algae": [],
    "grasshopper": ["grass"], "mouse": ["grass"], "zooplankton": ["algae"],
    "frog": ["grasshopper"], "snake": ["mouse", "frog"],
    "small fish": ["zooplankton"], "hawk": ["snake", "mouse"],
    "heron": ["small fish", "frog"],
}


def trophic_level(species: str, web=WEB, _memo=None) -> float:
    """1 for producers, else 1 + mean level of the prey."""
    memo = {} if _memo is None else _memo
    if species in memo:
        return memo[species]
    prey = web[species]
    lvl = 1.0 if not prey else 1 + sum(trophic_level(p, web, memo) for p in prey) / len(prey)
    memo[species] = lvl
    return lvl


def energy(species: str, producer_energy: float = 10000.0, efficiency=0.10) -> float:
    """Energy available at a species' level under the 10% rule."""
    return producer_energy * efficiency ** (trophic_level(species) - 1)


def main() -> None:
    for sp in sorted(WEB, key=trophic_level):
        print(f"{sp:12s} level {trophic_level(sp):.2f}  energy {energy(sp):9.2f} kcal")


if __name__ == "__main__":
    main()
