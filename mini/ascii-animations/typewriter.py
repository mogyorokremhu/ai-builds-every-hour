#!/usr/bin/env python3
"""A typewriter types a few lines with random typo-and-backspace corrections and a carriage-return bell."""
import argparse, random, sys, time

LINES = ["The quick brown fox", "jumps over the lazy dog.", "Pack my box with five", "dozen liquor jugs."]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fps", type=float, default=14)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--typos", type=float, default=0.08, help="typo probability per letter")
    p.add_argument("--loops", type=int, default=0, help="0 = forever")
    a = p.parse_args()
    rng = random.Random(a.seed)
    delay = 1 / a.fps
    n = 0
    try:
        while a.loops == 0 or n < a.loops:
            n += 1
            for line in LINES:
                for ch in line:
                    if ch.isalpha() and rng.random() < a.typos:
                        sys.stdout.write(rng.choice("qwertyuiopasdfghjklzxcvbnm")); sys.stdout.flush(); time.sleep(delay * 2)
                        sys.stdout.write("\b \b"); sys.stdout.flush(); time.sleep(delay * 1.5)
                    sys.stdout.write(ch); sys.stdout.flush()
                    time.sleep(delay * rng.uniform(0.5, 1.5))
                sys.stdout.write("  *ding*\n"); sys.stdout.flush(); time.sleep(delay * 4)
            sys.stdout.write("\n")
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
