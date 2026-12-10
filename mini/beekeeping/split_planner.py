"""Plan how many nucs a strong hive can be split into without crashing the parent."""


def max_splits(frames_brood: int, frames_bees: int, min_per_nuc: int = 2) -> int:
    """Each nuc needs brood frames; leave the parent at least 4 brood frames."""
    spare = max(0, frames_brood - 4)
    by_brood = spare // min_per_nuc
    by_bees = max(0, frames_bees - 6) // 3
    return min(by_brood, by_bees)


def main() -> None:
    for brood, bees in [(10, 16), (6, 12), (5, 20), (14, 9)]:
        print(f"brood={brood} bee-frames={bees} -> {max_splits(brood, bees)} split(s)")


if __name__ == "__main__":
    main()
