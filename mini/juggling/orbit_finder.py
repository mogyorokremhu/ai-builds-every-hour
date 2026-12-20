"""Find the orbit (cycle of states) a siteswap traces through the juggling state graph.

Usage: python orbit_finder.py 531 441 3
A state is a bitmask: bit k set means a ball lands k beats from now.
"""
import sys


def step(state: int, throw: int) -> int:
    """Advance one beat: throw from the lowest slot (or rest if empty)."""
    if state & 1:
        if state & (1 << throw) and throw:
            raise ValueError("landing clash")
        return (state >> 1) | (1 << throw)
    if throw:
        raise ValueError("throw with an empty hand")
    return state >> 1


def orbit(pattern: str):
    site = [int(c, 36) for c in pattern]
    balls = sum(site) // len(site)
    state = (1 << balls) - 1  # start from the ground state
    for _ in range(len(site) * 4):  # settle into the cycle
        state = step_any(state, site, _)
    start, states = state, []
    for i in range(len(site)):
        states.append(state)
        state = step_any(state, site, i)
    return states, start


def step_any(state: int, site: list, beat: int) -> int:
    t = site[beat % len(site)]
    if state & 1:
        return (state >> 1) | (1 << (t - 1)) if t else state >> 1
    return state >> 1


def show(pattern: str) -> str:
    site = [int(c, 36) for c in pattern]
    if sum(site) % len(site):
        return f"{pattern}: not a valid siteswap"
    states, _ = orbit(pattern)
    w = max(site)
    rows = " -> ".join(format(s, f"0{w}b")[::-1] for s in states)
    return f"{pattern}: {rows}"


if __name__ == "__main__":
    for a in sys.argv[1:] or ["3", "441", "531"]:
        print(show(a))
