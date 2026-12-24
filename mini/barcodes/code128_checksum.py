"""Code 128 checksum calculator for Code Set B text."""
import sys


def code128b_values(text: str) -> list[int]:
    """Symbol values for printable ASCII (space=0 ... DEL-1=94)."""
    for ch in text:
        if not 32 <= ord(ch) <= 126:
            raise ValueError(f"unsupported character {ch!r}")
    return [ord(c) - 32 for c in text]


def checksum(text: str) -> int:
    """Start B (104) plus position-weighted sum, mod 103."""
    total = 104
    for i, v in enumerate(code128b_values(text), start=1):
        total += i * v
    return total % 103


if __name__ == "__main__":
    s = sys.argv[1] if len(sys.argv) > 1 else "Hello"
    print(f"{s!r}: values={code128b_values(s)} checksum={checksum(s)}")
