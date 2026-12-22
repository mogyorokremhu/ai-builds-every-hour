"""Salt check: salt grams and baker's percent for a flour weight, with a taste verdict."""
import sys


def salt_for(flour: float, pct: float = 2.0) -> float:
    """Grams of salt for `flour` grams at `pct` baker's percent."""
    return round(flour * pct / 100, 1)


def verdict(pct: float) -> str:
    if pct < 1.5:
        return "bland, and fermentation will run fast"
    if pct <= 2.2:
        return "normal range"
    if pct <= 2.6:
        return "salty; slows fermentation"
    return "too salty"


if __name__ == "__main__":
    flour = float(sys.argv[1]) if len(sys.argv) > 1 else 500
    for p in (1.8, 2.0, 2.2, 2.5):
        print(f"{p:.1f}% -> {salt_for(flour, p):>5} g  ({verdict(p)})")
