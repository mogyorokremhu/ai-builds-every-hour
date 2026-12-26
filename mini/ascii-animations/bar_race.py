#!/usr/bin/env python3
"""Bar race: bars with random-walk scores overtaking each other, sorted live.

Usage: python bar_race.py [--frames N] [--seed S]
"""
import argparse
import random
import sys
import time

NAMES = ["Alder", "Birch", "Cedar", "Dogwood", "Elm", "Fir", "Ginkgo", "Hazel"]


def step(scores, rng):
    for k in scores:
        scores[k] = max(1.0, scores[k] + rng.uniform(-1.5, 2.5))


def render(scores, width=40):
    top = max(scores.values())
    lines = []
    for name, v in sorted(scores.items(), key=lambda kv: -kv[1]):
        n = int(v / top * width)
        lines.append(f"{name:<8}|{'#' * n:<{width}}| {v:6.1f}")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=120)
    p.add_argument("--seed", type=int, default=7)
    a = p.parse_args()
    rng = random.Random(a.seed)
    scores = {n: rng.uniform(5, 20) for n in NAMES}
    for _ in range(a.frames):
        step(scores, rng)
        sys.stdout.write("\x1b[H\x1b[2J" + render(scores) + "\n")
        sys.stdout.flush()
        time.sleep(0.08)


if __name__ == "__main__":
    main()
