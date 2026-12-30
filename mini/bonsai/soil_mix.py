"""Bonsai soil mix by species type: parts akadama / pumice / lava rock / organic."""
import sys

MIXES = {
    "pine": (2, 2, 1, 0),
    "juniper": (2, 2, 1, 0),
    "maple": (3, 1, 1, 0),
    "ficus": (2, 1, 1, 1),
    "azalea": (1, 1, 0, 3),
}


def mix(species: str, total_liters: float = 1.0) -> dict:
    parts = MIXES[species]
    s = sum(parts)
    names = ("akadama", "pumice", "lava", "organic")
    return {n: round(total_liters * p / s, 3) for n, p in zip(names, parts)}


if __name__ == "__main__":
    sp = sys.argv[1] if len(sys.argv) > 1 else "pine"
    l = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    print(sp, l, "L:", mix(sp, l))
