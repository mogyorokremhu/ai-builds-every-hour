"""Tally brood-frame inspections into a per-frame pattern score and a hive summary."""


def brood_pattern(capped: int, empty: int) -> float:
    """Fraction of brood-area cells that are capped (solid pattern is above 0.85)."""
    total = capped + empty
    return capped / total if total else 0.0


def summarise(frames: list[tuple[int, int]]) -> str:
    scores = [brood_pattern(c, e) for c, e in frames]
    avg = sum(scores) / len(scores)
    verdict = "solid" if avg > 0.85 else "spotty" if avg > 0.6 else "poor"
    return f"{len(frames)} frames, mean pattern {avg:.0%} ({verdict})"


def main() -> None:
    print(summarise([(880, 90), (910, 60), (700, 250)]))
    print(summarise([(400, 380), (350, 300)]))


if __name__ == "__main__":
    main()
