"""Bounce-back height of a yo-yo dropped on its string: each bottom snap loses a fraction.

Usage: python bounce_height.py [drop_m] [efficiency] [bounces]
"""
import sys


def heights(drop: float, eff: float, n: int) -> list:
    out, h = [], drop
    for _ in range(n):
        h *= eff * eff  # energy scales with efficiency^2 of speed
        out.append(h)
    return out


def main() -> None:
    drop = float(sys.argv[1]) if len(sys.argv) > 1 else 0.8
    eff = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    for i, h in enumerate(heights(drop, eff, n), 1):
        print(f"bounce {i}: {h:.3f} m")


if __name__ == "__main__":
    main()
