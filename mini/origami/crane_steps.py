"""Paper crane: model the classic fold sequence as a crease-count and layer-count table."""
from __future__ import annotations

# (name, creases added, layers at the thickest point after the step)
STEPS = [
    ("pre-crease diagonals", 2, 1),
    ("pre-crease midlines", 2, 1),
    ("collapse into square base", 0, 4),
    ("fold flaps to centre line", 4, 4),
    ("petal fold (front and back)", 4, 8),
    ("fold legs to centre", 4, 8),
    ("inside reverse folds (neck and tail)", 2, 12),
    ("shape the head", 1, 12),
    ("spread the wings", 0, 8),
]


def total_creases() -> int:
    return sum(c for _, c, _ in STEPS)


def thickest() -> tuple[str, int]:
    name, _, layers = max(STEPS, key=lambda s: s[2])
    return name, layers


def table() -> str:
    rows = [f"{i + 1:>2}. {n:<40} +{c} creases  {l:>2} layers" for i, (n, c, l) in enumerate(STEPS)]
    return "\n".join(rows)


if __name__ == "__main__":
    print(table())
    print("total creases:", total_creases(), "| thickest:", *thickest())
