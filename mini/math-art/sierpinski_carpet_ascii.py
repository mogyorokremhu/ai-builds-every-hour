"""Sierpinski carpet via base-3 digits. Usage: python sierpinski_carpet_ascii.py [order]"""
import sys


def is_filled(x: int, y: int) -> bool:
    """A cell is a hole if some base-3 digit position has digit 1 in both x and y."""
    while x or y:
        if x % 3 == 1 and y % 3 == 1:
            return False
        x //= 3
        y //= 3
    return True


def carpet(order: int = 3) -> str:
    n = 3 ** order
    return "\n".join("".join("█" if is_filled(x, y) else " " for x in range(n)) for y in range(n))


if __name__ == "__main__":
    print(carpet(int(sys.argv[1]) if len(sys.argv) > 1 else 3))
