"""Rabin-Karp substring search with a rolling hash."""

BASE = 256
MOD = 1_000_000_007


def search(text: str, p: str) -> list[int]:
    """All start indices of p in text (hash match, then verified)."""
    n, m = len(text), len(p)
    if m == 0 or m > n:
        return []
    high = pow(BASE, m - 1, MOD)
    hp = ht = 0
    for i in range(m):
        hp = (hp * BASE + ord(p[i])) % MOD
        ht = (ht * BASE + ord(text[i])) % MOD
    out = []
    for i in range(n - m + 1):
        if hp == ht and text[i:i + m] == p:
            out.append(i)
        if i < n - m:
            ht = ((ht - ord(text[i]) * high) * BASE + ord(text[i + m])) % MOD
    return out


if __name__ == "__main__":
    print(search("abracadabra abracadabra", "abra"))
    assert search("aaaa", "aa") == [0, 1, 2]
