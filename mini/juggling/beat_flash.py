"""Turn a siteswap into a metronome-style beat sheet: which beats are catches, throws, or rests.

Usage: python beat_flash.py 531 [beats]
"""
import sys


def sheet(pattern: str, beats: int = 12) -> str:
    site = [int(c, 36) for c in pattern]
    n = len(site)
    catches = set()
    lines = []
    for b in range(beats):
        t = site[b % n]
        if t:
            catches.add(b + t)
        action = []
        if b in catches:
            action.append("catch")
        action.append(f"throw {t}" if t else "rest")
        mark = "R" if b % 2 == 0 else "L"
        lines.append(f"beat {b:2d} {mark}: " + " + ".join(action))
    return "\n".join(lines)


if __name__ == "__main__":
    pat = sys.argv[1] if len(sys.argv) > 1 else "531"
    print(sheet(pat, int(sys.argv[2]) if len(sys.argv) > 2 else 10))
