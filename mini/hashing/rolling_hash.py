"""Rabin-Karp rolling hash: find all occurrences of a pattern, compared against str.find."""

BASE, MOD = 256, 1_000_000_007


def rabin_karp(text: str, pattern: str) -> list[int]:
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []
    top = pow(BASE, m - 1, MOD)
    hp = ht = 0
    for i in range(m):
        hp = (hp * BASE + ord(pattern[i])) % MOD
        ht = (ht * BASE + ord(text[i])) % MOD
    hits = []
    for i in range(n - m + 1):
        if hp == ht and text[i:i + m] == pattern:  # verify to rule out collisions
            hits.append(i)
        if i < n - m:
            ht = ((ht - ord(text[i]) * top) * BASE + ord(text[i + m])) % MOD
    return hits


def naive(text: str, pattern: str) -> list[int]:
    out, i = [], text.find(pattern)
    while i != -1:
        out.append(i)
        i = text.find(pattern, i + 1)
    return out


if __name__ == "__main__":
    import random
    random.seed(1)
    for _ in range(300):
        t = "".join(random.choice("ab") for _ in range(random.randint(1, 60)))
        p = "".join(random.choice("ab") for _ in range(random.randint(1, 4)))
        assert rabin_karp(t, p) == naive(t, p), (t, p)
    print(rabin_karp("abracadabra", "abra"))  # [0, 7]
