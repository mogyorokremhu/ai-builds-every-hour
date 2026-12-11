#!/usr/bin/env python3
"""A three-lamp traffic light cycling green -> yellow -> red, with a walk-signal countdown during red."""
import argparse, time

PHASES = [("GREEN", 32, 5), ("YELLOW", 33, 2), ("RED", 31, 6)]


def render(active: str, color: int, left: int, color_on: bool) -> str:
    def lamp(name: str) -> str:
        on = name == active
        c = f"\033[{color if on else 90}m" if color_on else ""
        end = "\033[0m" if color_on else ""
        return f"  {c}({'#' if on else ' '}){end}"
    rows = ["  .---.", *[lamp(n) for n, _, _ in PHASES[::-1]], "  '---'", "    |", "    |"]
    walk = f"  WALK in {left}s" if active == "RED" else "  DON'T WALK"
    return "\n".join(rows) + f"\n{walk:<20}"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--speed", type=float, default=1.0, help="seconds per tick")
    p.add_argument("--cycles", type=int, default=0, help="0 = forever")
    p.add_argument("--no-color", action="store_true")
    a = p.parse_args()
    n = 0
    try:
        while a.cycles == 0 or n < a.cycles:
            n += 1
            for name, color, secs in PHASES:
                for left in range(secs, 0, -1):
                    print("\033[H\033[J" + render(name, color, left, not a.no_color), flush=True)
                    time.sleep(a.speed)
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
