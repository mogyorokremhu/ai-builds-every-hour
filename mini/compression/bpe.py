"""Byte-pair encoding: repeatedly merge the most frequent adjacent pair into a new symbol."""
from collections import Counter


def train(text: str, merges: int) -> list[tuple[str, str]]:
    """Learn up to ``merges`` pair merges from ``text``."""
    seq, rules = list(text), []
    for _ in range(merges):
        pairs = Counter(zip(seq, seq[1:]))
        if not pairs:
            break
        (a, b), n = pairs.most_common(1)[0]
        if n < 2:
            break
        rules.append((a, b))
        seq = _merge(seq, a, b)
    return rules


def _merge(seq: list[str], a: str, b: str) -> list[str]:
    out, i = [], 0
    while i < len(seq):
        if i + 1 < len(seq) and seq[i] == a and seq[i + 1] == b:
            out.append(a + b)
            i += 2
        else:
            out.append(seq[i])
            i += 1
    return out


def encode(text: str, rules: list[tuple[str, str]]) -> list[str]:
    seq = list(text)
    for a, b in rules:
        seq = _merge(seq, a, b)
    return seq


def decode(tokens: list[str]) -> str:
    return "".join(tokens)


if __name__ == "__main__":
    s = "low lower lowest low low newer newest"
    rules = train(s, 8)
    toks = encode(s, rules)
    assert decode(toks) == s
    print("rules:", rules)
    print(f"{len(s)} chars -> {len(toks)} tokens:", toks)
