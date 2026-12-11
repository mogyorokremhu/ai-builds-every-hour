"""Second-chance (clock) page replacement vs FIFO. Usage: python clock_page_replacement.py"""
from __future__ import annotations


def clock(refs: list[int], frames: int) -> int:
    """Count page faults using the clock algorithm with reference bits."""
    slots: list[int | None] = [None] * frames
    bits = [0] * frames
    hand = faults = 0
    for p in refs:
        if p in slots:
            bits[slots.index(p)] = 1
            continue
        faults += 1
        while slots[hand] is not None and bits[hand]:
            bits[hand] = 0
            hand = (hand + 1) % frames
        slots[hand], bits[hand] = p, 1
        hand = (hand + 1) % frames
    return faults


def fifo(refs: list[int], frames: int) -> int:
    mem: list[int] = []
    faults = 0
    for p in refs:
        if p not in mem:
            faults += 1
            if len(mem) == frames:
                mem.pop(0)
            mem.append(p)
    return faults


if __name__ == "__main__":
    refs = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    for f in range(2, 6):
        print(f"{f} frames: FIFO={fifo(refs, f):2d} clock={clock(refs, f):2d}")
