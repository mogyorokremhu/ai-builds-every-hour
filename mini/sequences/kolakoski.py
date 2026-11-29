"""Kolakoski sequence over {1,2}: it describes its own run lengths."""


def kolakoski(n: int) -> list[int]:
    seq = [1, 2, 2]
    i = 2  # index of the run length being consumed
    while len(seq) < n:
        nxt = 1 if seq[-1] == 2 else 2
        seq.extend([nxt] * seq[i])
        i += 1
    return seq[:n]


def run_lengths(seq: list[int]) -> list[int]:
    out, i = [], 0
    while i < len(seq):
        j = i
        while j < len(seq) and seq[j] == seq[i]:
            j += 1
        out.append(j - i)
        i = j
    return out


if __name__ == "__main__":
    k = kolakoski(60)
    assert k[:12] == [1, 2, 2, 1, 1, 2, 1, 2, 2, 1, 2, 2]
    runs = run_lengths(k)[:-1]  # last run may be truncated
    assert runs == k[: len(runs)]
    ones = k.count(1) / len(k)
    print("".join(map(str, k)), f"density of 1s ~ {ones:.2f}")
