"""SimHash: locality-sensitive fingerprint; similar texts have small Hamming distance."""
import hashlib
import re


def _h64(token: str) -> int:
    return int.from_bytes(hashlib.md5(token.encode()).digest()[:8], "big")


def simhash(text: str, bits: int = 64) -> int:
    """Return a `bits`-wide SimHash of the word tokens in `text`."""
    counts = [0] * bits
    for tok in re.findall(r"\w+", text.lower()):
        h = _h64(tok)
        for i in range(bits):
            counts[i] += 1 if (h >> i) & 1 else -1
    return sum(1 << i for i in range(bits) if counts[i] > 0)


def hamming(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


if __name__ == "__main__":
    a = "the quick brown fox jumps over the lazy dog near the river bank"
    b = "the quick brown fox jumped over the lazy dog near the river bank"
    c = "completely different sentence about hashing algorithms and bits"
    sa, sb, sc = simhash(a), simhash(b), simhash(c)
    print("a~b distance:", hamming(sa, sb))
    print("a~c distance:", hamming(sa, sc))
    assert hamming(sa, sa) == 0
    assert hamming(sa, sb) < hamming(sa, sc)
    print("ok")
