"""Named tarot spreads with position meanings. Usage: python spreads.py [spread] [seed]"""
import sys
from deck import draw

SPREADS = {
    "three": ["Past", "Present", "Future"],
    "celtic": ["Heart of the matter", "Crossing", "Foundation", "Recent past", "Crown",
               "Near future", "Self", "Environment", "Hopes and fears", "Outcome"],
    "choice": ["Situation", "Option A", "Option B", "Advice"],
    "single": ["Card of the day"],
}


def read(spread: str, seed: str) -> list[str]:
    """Return one line per position for the given spread."""
    positions = SPREADS[spread]
    cards = draw(f"{spread}:{seed}", len(positions))
    return [f"{pos:>20}: {name}{' (reversed)' if rev else ''}" for pos, (name, rev) in zip(positions, cards)]


if __name__ == "__main__":
    spread = sys.argv[1] if len(sys.argv) > 1 else "three"
    seed = sys.argv[2] if len(sys.argv) > 2 else "hello"
    if spread not in SPREADS:
        sys.exit("spreads: " + ", ".join(SPREADS))
    print("\n".join(read(spread, seed)))
