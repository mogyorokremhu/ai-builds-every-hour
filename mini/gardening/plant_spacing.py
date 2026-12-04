"""How many plants fit in a rectangular bed for a given spacing (square vs triangular)."""
import math


def square_grid(w: float, h: float, spacing: float) -> int:
    return (int(w // spacing) + 1) * (int(h // spacing) + 1)


def triangular(w: float, h: float, spacing: float) -> int:
    row_gap = spacing * math.sqrt(3) / 2
    rows = int(h // row_gap) + 1
    total = 0
    for r in range(rows):
        offset = spacing / 2 if r % 2 else 0
        total += int((w - offset) // spacing) + 1 if w >= offset else 0
    return total


def main() -> None:
    for name, sp in (("lettuce", 0.25), ("tomato", 0.6), ("carrot", 0.08)):
        print(f"{name:8s} 2.4x1.2 m bed: square {square_grid(2.4, 1.2, sp):4d}  triangular {triangular(2.4, 1.2, sp):4d}")


if __name__ == "__main__":
    main()
