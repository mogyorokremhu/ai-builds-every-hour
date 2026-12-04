"""Expected number of runs and flips until HH / HT patterns (Penney-style)."""
import random


def flips_until(pattern: str, rng: random.Random) -> int:
    """Flip a fair coin until `pattern` (e.g. 'HH') appears; return flips used."""
    buf = ""
    n = 0
    while not buf.endswith(pattern):
        buf += rng.choice("HT")
        n += 1
    return n


if __name__ == "__main__":
    rng = random.Random(1)
    for pat in ("HH", "HT", "HHH", "HTH"):
        avg = sum(flips_until(pat, rng) for _ in range(20000)) / 20000
        print(f"{pat}: average {avg:.2f} flips (theory: HH=6, HT=4, HHH=14, HTH=10)")
