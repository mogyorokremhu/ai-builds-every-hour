"""Working-set model: pages touched in the last window references; a process thrashes if the frames it owns are fewer. Usage: python thrashing_working_set.py"""
from __future__ import annotations
import random


def working_set_sizes(refs: list[int], window: int) -> list[int]:
    """Size of the working set after each reference."""
    return [len(set(refs[max(0, i - window + 1): i + 1])) for i in range(len(refs))]


def faults_fixed_frames(refs: list[int], frames: int) -> int:
    """LRU faults with a fixed frame allocation."""
    cache: list[int] = []
    faults = 0
    for p in refs:
        if p in cache:
            cache.remove(p)
        else:
            faults += 1
            if len(cache) >= frames:
                cache.pop(0)
        cache.append(p)
    return faults


if __name__ == "__main__":
    rng = random.Random(3)
    refs: list[int] = []
    for base in (0, 20, 40):  # three program phases with 6 hot pages each
        refs += [base + rng.randrange(6) for _ in range(120)]
    ws = working_set_sizes(refs, 20)
    print("max working set (window 20):", max(ws))
    for frames in (3, 5, 6, 8):
        print(f"frames={frames}: faults={faults_fixed_frames(refs, frames)} of {len(refs)}")
