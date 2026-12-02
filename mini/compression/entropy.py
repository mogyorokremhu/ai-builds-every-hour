"""Shannon entropy: the lower bound on bits/symbol for an order-0 model."""
import math
from collections import Counter


def entropy(text: str) -> float:
    n = len(text)
    return -sum(c / n * math.log2(c / n) for c in Counter(text).values()) if n else 0.0


def bound_bytes(text: str) -> float:
    """Minimum size in bytes for any order-0 code of this text."""
    return entropy(text) * len(text) / 8


if __name__ == "__main__":
    for s in ("aaaaaaaa", "abababab", "abracadabra", "the quick brown fox jumps over the lazy dog"):
        print(f"{s[:24]!r:28} H={entropy(s):.3f} bits/sym  bound={bound_bytes(s):.1f} B of {len(s)}")
    assert entropy("aaaa") == 0.0
    assert abs(entropy("abab") - 1.0) < 1e-9
