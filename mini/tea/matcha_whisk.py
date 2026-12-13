"""Matcha usucha vs koicha: grams of powder and water for a bowl."""
import sys

STYLES = {"usucha": (2.0, 70), "koicha": (4.0, 40)}  # grams powder, ml water


def bowl(style: str, bowls: int = 1) -> tuple[float, float]:
    g, ml = STYLES[style]
    return g * bowls, ml * bowls


if __name__ == "__main__":
    style = sys.argv[1] if len(sys.argv) > 1 else "usucha"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    g, ml = bowl(style, n)
    print(f"{n} bowl(s) of {style}: {g:g} g matcha, {ml:g} ml water at ~80C")
