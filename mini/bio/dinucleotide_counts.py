"""Count the 16 dinucleotides and compute observed/expected ratios."""
from itertools import product


def dinuc_counts(seq: str) -> dict[str, int]:
    seq = seq.upper()
    out = {a + b: 0 for a, b in product("ACGT", repeat=2)}
    for i in range(len(seq) - 1):
        k = seq[i:i + 2]
        if k in out:
            out[k] += 1
    return out


def obs_exp(seq: str) -> dict[str, float]:
    seq = seq.upper()
    n = len(seq)
    c = dinuc_counts(seq)
    res = {}
    for k, v in c.items():
        ea = seq.count(k[0]) / n if n else 0
        eb = seq.count(k[1]) / n if n else 0
        exp = ea * eb * (n - 1)
        res[k] = v / exp if exp else 0.0
    return res


if __name__ == "__main__":
    c = dinuc_counts("ACGTAC")
    assert c["AC"] == 2 and c["CG"] == 1 and sum(c.values()) == 5
    assert obs_exp("") ["AA"] == 0.0
    print({k: v for k, v in c.items() if v})
