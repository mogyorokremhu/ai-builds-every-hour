"""Estimate how often each hand throws and how high, for a vanilla (async) siteswap.

Usage: python hand_load.py 531 645
Odd beats go to the left hand, even beats to the right (alternating hands).
"""
import sys


def load(pattern: str) -> dict:
    site = [int(c, 36) for c in pattern]
    n = len(site)
    # an odd-length pattern swaps hands each repeat, so unroll to even length
    seq = site * (2 if n % 2 else 1)
    hands = {"R": [], "L": []}
    for i, t in enumerate(seq):
        if t:
            hands["R" if i % 2 == 0 else "L"].append(t)
    out = {}
    for h, ts in hands.items():
        out[h] = {"throws": len(ts), "avg_height": round(sum(ts) / len(ts), 2) if ts else 0.0,
                  "max": max(ts, default=0)}
    out["balanced"] = out["R"]["throws"] == out["L"]["throws"]
    return out


if __name__ == "__main__":
    for a in sys.argv[1:] or ["3", "531", "645", "441"]:
        r = load(a)
        print(f"{a}: R {r['R']} | L {r['L']} | balanced={r['balanced']}")
