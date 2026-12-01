"""Print a text ruler with tick marks and column numbers.

Usage: python ruler.py [width]
"""
import sys


def ruler(width: int = 80) -> str:
    """Return a three-line ruler: tens digits, ones digits, tick marks."""
    tens = "".join(str((i // 10) % 10) if i % 10 == 0 else " " for i in range(width))
    ones = "".join(str(i % 10) for i in range(width))
    ticks = "".join("|" if i % 10 == 0 else ("+" if i % 5 == 0 else ".") for i in range(width))
    return "\n".join((tens, ones, ticks))


if __name__ == "__main__":
    print(ruler(int(sys.argv[1]) if len(sys.argv) > 1 else 80))
