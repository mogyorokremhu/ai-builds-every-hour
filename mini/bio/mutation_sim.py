"""Simulate point mutations on a sequence and report transitions vs transversions."""
import random

TRANSITION = {"A": "G", "G": "A", "C": "T", "T": "C"}


def mutate(seq: str, rate: float, rng: random.Random, ts_bias: float = 0.67):
    out, ts, tv = [], 0, 0
    for ch in seq:
        if rng.random() < rate:
            if rng.random() < ts_bias:
                out.append(TRANSITION[ch]); ts += 1
            else:
                out.append(rng.choice([b for b in "ACGT" if b not in (ch, TRANSITION[ch])])); tv += 1
        else:
            out.append(ch)
    return "".join(out), ts, tv


if __name__ == "__main__":
    rng = random.Random(42)
    seq = "".join(rng.choice("ACGT") for _ in range(2000))
    new, ts, tv = mutate(seq, 0.05, rng)
    diff = sum(a != b for a, b in zip(seq, new))
    print(f"mutations={diff} transitions={ts} transversions={tv} ratio={ts / max(tv, 1):.2f}")
    assert diff == ts + tv
