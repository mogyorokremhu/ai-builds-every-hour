"""Canonical Huffman: rebuild a prefix code from code lengths alone (as DEFLATE does)."""
import heapq
from collections import Counter


def code_lengths(text: str) -> dict[str, int]:
    """Huffman code length per symbol."""
    freq = Counter(text)
    if len(freq) == 1:
        return {next(iter(freq)): 1}
    heap = [(n, i, [s]) for i, (s, n) in enumerate(sorted(freq.items()))]
    heapq.heapify(heap)
    depth = dict.fromkeys(freq, 0)
    tie = len(heap)
    while len(heap) > 1:
        n1, _, a = heapq.heappop(heap)
        n2, _, b = heapq.heappop(heap)
        for s in a + b:
            depth[s] += 1
        heapq.heappush(heap, (n1 + n2, tie, a + b))
        tie += 1
    return depth


def canonical_codes(lengths: dict[str, int]) -> dict[str, str]:
    """Assign codes by (length, symbol) order; only the lengths need to be stored."""
    codes, code, prev = {}, 0, 0
    for sym, ln in sorted(lengths.items(), key=lambda kv: (kv[1], kv[0])):
        code <<= ln - prev
        codes[sym] = format(code, f"0{ln}b")
        code += 1
        prev = ln
    return codes


def decode(bits: str, codes: dict[str, str]) -> str:
    rev, out, cur = {v: k for k, v in codes.items()}, [], ""
    for b in bits:
        cur += b
        if cur in rev:
            out.append(rev[cur])
            cur = ""
    return "".join(out)


if __name__ == "__main__":
    s = "abracadabra alakazam"
    lens = code_lengths(s)
    codes = canonical_codes(lens)
    bits = "".join(codes[c] for c in s)
    assert decode(bits, canonical_codes(lens)) == s
    for sym, c in sorted(codes.items(), key=lambda kv: (len(kv[1]), kv[0])):
        print(repr(sym), c)
    print(len(bits), "bits vs", 8 * len(s))
