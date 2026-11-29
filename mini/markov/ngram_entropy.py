"""Estimate the per-character entropy of a text from order-k Markov statistics."""
import math
from collections import Counter, defaultdict


def conditional_entropy(text: str, k: int) -> float:
    """H(next char | previous k chars) in bits, from empirical counts."""
    ctx: dict[str, Counter] = defaultdict(Counter)
    for i in range(k, len(text)):
        ctx[text[i - k:i]][text[i]] += 1
    total = len(text) - k
    h = 0.0
    for counts in ctx.values():
        n = sum(counts.values())
        for c in counts.values():
            h -= (c / total) * math.log2(c / n)
    return h


if __name__ == "__main__":
    sample = ("the quick brown fox jumps over the lazy dog and then the dog chases the fox "
              "around the barn while the farmer watches the two of them run ") * 3
    hs = [conditional_entropy(sample, k) for k in range(4)]
    for k, h in enumerate(hs):
        print(f"order {k}: {h:.3f} bits/char")
    assert all(a >= b - 1e-9 for a, b in zip(hs, hs[1:]))
    assert hs[0] > 3
    print("ok")
