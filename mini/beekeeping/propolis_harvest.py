"""Estimate propolis yield from a propolis trap over a season."""


def trap_yield(traps: int = 2, weeks: int = 12, grams_per_trap_week: float = 4.5, sticky_factor: float = 1.0) -> float:
    """Total grams scraped; warm weeks and strong colonies raise sticky_factor."""
    return traps * weeks * grams_per_trap_week * sticky_factor


def tincture_bottles(grams: float, ratio: float = 0.3, bottle_ml: int = 30) -> int:
    """Bottles of 30% propolis tincture (grams per 100 ml = ratio*100)."""
    ml = grams / (ratio * 100) * 100
    return int(ml // bottle_ml)


def main() -> None:
    for f in (0.6, 1.0, 1.4):
        g = trap_yield(sticky_factor=f)
        print(f"stickiness {f}: {g:.0f} g -> {tincture_bottles(g)} bottles")


if __name__ == "__main__":
    main()
