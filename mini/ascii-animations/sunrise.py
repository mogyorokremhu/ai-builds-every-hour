#!/usr/bin/env python3
"""Sunrise: the sun climbs over a horizon while the sky shifts from night to day.

Usage: python sunrise.py [--frames N] [--fps 10]
"""
import argparse
import math
import sys
import time

W, H = 60, 16
HORIZON = 12
SKY = " .:-=+*#"


def frame(t):
    """t in 0..1: 0 = night, 1 = full day."""
    sun_y = HORIZON + 3 - t * (HORIZON + 1)
    sun_x = W // 2
    level = int(t * (len(SKY) - 1))
    rows = []
    for y in range(H):
        row = ""
        for x in range(W):
            if y >= HORIZON:
                row += "~" if (x + y + int(t * 20)) % 4 == 0 else "="
            elif math.hypot((x - sun_x) / 2, y - sun_y) < 2.2:
                row += "O"
            elif t < 0.4 and (x * 7 + y * 13) % 29 == 0:
                row += "*"
            else:
                glow = max(0, 1 - math.hypot((x - sun_x) / 4, y - sun_y) / 6)
                row += SKY[min(len(SKY) - 1, level // 3 + int(glow * 3))] if glow or t > 0.6 else " "
        rows.append(row)
    return "\n".join(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, default=60)
    ap.add_argument("--fps", type=float, default=10)
    a = ap.parse_args()
    for i in range(a.frames):
        sys.stdout.write("\x1b[H\x1b[2J" + frame(i / max(1, a.frames - 1)) + "\n")
        sys.stdout.flush()
        time.sleep(1 / a.fps)


if __name__ == "__main__":
    main()
