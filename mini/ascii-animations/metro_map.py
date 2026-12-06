#!/usr/bin/env python3
"""Metro map: trains shuttle along a small ASCII subway line, stopping at stations.

Usage: python metro_map.py [--frames N] [--fps 10]
"""
import argparse
import sys
import time

LINE = 60
STATIONS = [3, 15, 28, 41, 56]
NAMES = ["Alder", "Birch", "Cedar", "Elm", "Fir"]


def frame(t):
    period = 2 * (LINE - 1)
    track = ["-"] * LINE
    for s in STATIONS:
        track[s] = "O"
    for k, off in enumerate((0, period // 2)):
        pos = (t + off) % period
        pos = pos if pos < LINE else period - pos
        pos = int(pos)
        for d, c in enumerate("[=]"):
            if 0 <= pos + d < LINE:
                track[pos + d] = c
    labels = [" "] * (LINE + 6)
    for s, n in zip(STATIONS, NAMES):
        for i, c in enumerate(n):
            if s + i < len(labels):
                labels[s + i] = c
    return "".join(track) + "\n" + "".join(labels).rstrip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--frames", type=int, default=240)
    p.add_argument("--fps", type=float, default=10)
    a = p.parse_args()
    for f in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(f) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
