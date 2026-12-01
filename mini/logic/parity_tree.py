"""Even/odd parity generator as a balanced XOR tree, with depth and error detection."""
from functools import reduce
from operator import xor


def parity_tree(bits: list[int]) -> tuple[int, int]:
    """Return (parity, tree depth) using pairwise XOR layers."""
    layer, depth = list(bits), 0
    while len(layer) > 1:
        nxt = [layer[i] ^ layer[i + 1] for i in range(0, len(layer) - 1, 2)]
        if len(layer) % 2:
            nxt.append(layer[-1])
        layer, depth = nxt, depth + 1
    return (layer[0] if layer else 0), depth


if __name__ == "__main__":
    data = [1, 0, 1, 1, 0, 1, 0]
    p, d = parity_tree(data)
    assert p == reduce(xor, data)
    word = data + [p]  # even-parity word
    assert parity_tree(word)[0] == 0
    word[2] ^= 1  # single-bit error is detected
    assert parity_tree(word)[0] == 1
    print(f"parity={p} depth={d}")
    print("ok")
