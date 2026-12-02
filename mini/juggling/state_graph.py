"""Juggling state graph: list the states reachable for N balls with max throw H.

Usage: python state_graph.py BALLS MAXTHROW
A state is a bitmask of which future beats have a ball landing (bit 0 = now).
"""
import sys


def transitions(state: int, h: int) -> list[tuple[int, int]]:
    """Return (throw, next_state) pairs from a state."""
    if state & 1:
        return [(t, (state >> 1) | (1 << (t - 1))) for t in range(1, h + 1)
                if not (state >> 1) & (1 << (t - 1))]
    return [(0, state >> 1)]


def states(balls: int, h: int) -> list[int]:
    return [s for s in range(1 << h) if bin(s).count("1") == balls]


if __name__ == "__main__":
    b = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    h = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    sts = states(b, h)
    print(f"{len(sts)} states for {b} balls, max throw {h}")
    for s in sts:
        label = format(s, f"0{h}b")[::-1]
        outs = ", ".join(f"{t}->{format(n, f'0{h}b')[::-1]}" for t, n in transitions(s, h))
        print(f"{label}: {outs}")
