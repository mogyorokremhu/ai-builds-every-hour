"""Cantor set drawn level by level. Usage: python cantor_dust_ascii.py [levels]"""
import sys


def cantor(levels: int = 5) -> str:
    """Each row removes the middle third of every remaining segment."""
    width = 3 ** (levels - 1)
    row = [True] * width
    rows = []
    seg = width
    for _ in range(levels):
        rows.append("".join("█" if c else " " for c in row))
        third = seg // 3
        if third == 0:
            break
        for start in range(0, width, seg):
            for k in range(start + third, start + 2 * third):
                row[k] = False
        seg = third
    return "\n".join(rows)


if __name__ == "__main__":
    print(cantor(int(sys.argv[1]) if len(sys.argv) > 1 else 5))
