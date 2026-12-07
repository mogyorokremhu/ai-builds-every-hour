"""Villanelle skeleton generator: lays out the A1/A2 refrains over 19 lines.

Usage: python villanelle.py "Line one refrain" "Line two refrain"
"""
import sys


def villanelle(a1: str, a2: str) -> list[str]:
    """Return the 19 lines: refrains A1/A2 alternate, (a)/(b) are placeholders."""
    out = [a1, "(b) ...", a2]
    for i in range(1, 5):
        out += ["(a) ...", "(b) ...", a1 if i % 2 else a2]
    out += ["(a) ...", "(b) ...", a1, a2]
    return out


if __name__ == "__main__":
    a1 = sys.argv[1] if len(sys.argv) > 1 else "Do not go gentle"
    a2 = sys.argv[2] if len(sys.argv) > 2 else "Rage, rage against the dying"
    for i, line in enumerate(villanelle(a1, a2), 1):
        print(f"{i:2d} {line}")
