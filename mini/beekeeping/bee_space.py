"""Check hive dimensions against bee space (6-9 mm gaps stay free of comb and propolis)."""

BEE_SPACE = (6.0, 9.0)


def verdict(gap_mm: float) -> str:
    lo, hi = BEE_SPACE
    if gap_mm < lo:
        return "too tight: bees glue it with propolis"
    if gap_mm > hi:
        return "too wide: bees build brace comb"
    return "good bee space"


def main() -> None:
    for name, gap in [("top bar to lid", 8.0), ("frame to wall", 5.0), ("box to box", 11.5), ("frame spacing", 7.2)]:
        print(f"{name:15} {gap:4.1f} mm  {verdict(gap)}")


if __name__ == "__main__":
    main()
