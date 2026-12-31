"""Deals the minor arcana in suit-cycling order (wands, cups, swords, pentacles) and shows the ordered table. Usage: python suit_cycle.py [seed]"""
import random
import sys
from deck import build_deck, MAJOR

SUITS = ["Wands", "Cups", "Swords", "Pentacles"]


def cycle_deal(seed: int = 1) -> list[str]:
    rng = random.Random(seed)
    pools = {s: [c for c in build_deck() if c not in set(MAJOR) and s in c] for s in SUITS}
    for p in pools.values():
        rng.shuffle(p)
    out = []
    while any(pools.values()):
        for s in SUITS:
            if pools[s]:
                out.append(pools[s].pop())
    return out


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    deal = cycle_deal(seed)
    for i in range(0, 12, 4):
        print(" | ".join(f"{c:24s}" for c in deal[i:i + 4]))
    print(f"... {len(deal)} minor cards dealt")
