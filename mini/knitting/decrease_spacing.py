"""Evenly space decreases (or increases) across a row."""
import sys


def spacing(stitches: int, changes: int) -> list[int]:
    """Plain stitches between each change, spread as evenly as possible."""
    gaps = changes + 1
    base, extra = divmod(stitches - changes, gaps)
    return [base + (1 if i < extra else 0) for i in range(gaps)]


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    c = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    print("knit", ", dec, knit ".join(map(str, spacing(s, c))))
