"""Varroa mite load from an alcohol-wash sample and treatment threshold."""


def mites_per_100(mites: int, bees: int) -> float:
    """Mites per 100 bees in a sample."""
    return 100 * mites / bees if bees else 0.0


def needs_treatment(rate: float, threshold: float = 3.0) -> bool:
    return rate >= threshold


def main() -> None:
    for mites, bees in [(2, 300), (9, 300), (20, 310)]:
        r = mites_per_100(mites, bees)
        print(f"{mites} mites / {bees} bees = {r:.2f}% treat={needs_treatment(r)}")


if __name__ == "__main__":
    main()
