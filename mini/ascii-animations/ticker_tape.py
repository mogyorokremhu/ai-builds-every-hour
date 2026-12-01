#!/usr/bin/env python3
"""Ticker tape: a scrolling stock-style ticker of random-walk prices.

Usage: python ticker_tape.py [--frames N] [--fps 12] [--seed 1]
"""
import argparse
import random
import sys
import time

SYMS = ["ACME", "BOLT", "CYAN", "DUNE", "EMBR", "FLUX", "GLOW", "HEXA"]
W = 70


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=300)
    p.add_argument("--fps", type=float, default=12)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--no-color", action="store_true")
    a = p.parse_args()
    rnd = random.Random(a.seed)
    price = {s: rnd.uniform(20, 200) for s in SYMS}
    tape = ""
    for _ in range(a.frames):
        s = rnd.choice(SYMS)
        d = rnd.gauss(0, 1.2)
        price[s] = max(1.0, price[s] + d)
        arrow = "▲" if d >= 0 else "▼"
        tape += f" {s} {price[s]:7.2f} {arrow}{abs(d):.2f} |"
        view = tape[-W:]
        if not a.no_color:
            view = view.replace("▲", "\x1b[32m▲\x1b[0m").replace("▼", "\x1b[31m▼\x1b[0m")
        sys.stdout.write("\r\x1b[K" + view)
        sys.stdout.flush()
        time.sleep(1 / a.fps)
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
