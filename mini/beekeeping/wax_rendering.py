"""Estimate beeswax yield from old comb, cappings and burr comb, and how many candles it makes."""

YIELD_PCT = {"cappings": 0.70, "new comb": 0.60, "old brood comb": 0.15, "burr comb": 0.50}
CANDLE_G = 55.0  # wax per votive-size candle


def wax_grams(kind: str, weight_g: float) -> float:
    return weight_g * YIELD_PCT[kind]


def main() -> None:
    batch = {"cappings": 1200, "new comb": 800, "old brood comb": 2000, "burr comb": 400}
    total = 0.0
    for kind, w in batch.items():
        g = wax_grams(kind, w)
        total += g
        print(f"{kind:15s} {w:5d} g raw -> {g:6.0f} g wax")
    print(f"total {total:.0f} g = {int(total // CANDLE_G)} candles")


if __name__ == "__main__":
    main()
