"""ISBN-10 / ISBN-13 validation and conversion."""
import sys


def isbn10_valid(s: str) -> bool:
    s = s.replace("-", "")
    if len(s) != 10 or not s[:9].isdigit() or not (s[9].isdigit() or s[9] == "X"):
        return False
    return sum((10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(s)) % 11 == 0


def isbn13_valid(s: str) -> bool:
    s = s.replace("-", "")
    return len(s) == 13 and s.isdigit() and sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(s)) % 10 == 0


def to_isbn13(isbn10: str) -> str:
    """Convert a valid ISBN-10 to ISBN-13 (prefix 978, recomputed check digit)."""
    core = "978" + isbn10.replace("-", "")[:9]
    return core + str((10 - sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(core)) % 10) % 10)


if __name__ == "__main__":
    for s in sys.argv[1:] or ["0-306-40615-2", "080442957X", "9780306406157", "0306406153"]:
        t = s.replace("-", "")
        ok = isbn10_valid(t) if len(t) == 10 else isbn13_valid(t)
        extra = f" -> ISBN-13 {to_isbn13(t)}" if ok and len(t) == 10 else ""
        print(f"{s}: {'valid' if ok else 'INVALID'}{extra}")
