"""Lyndon factorization (Duval) and the minimal rotation of a string."""


def lyndon_factors(s: str) -> list[str]:
    out, i, n = [], 0, len(s)
    while i < n:
        j, k = i + 1, i
        while j < n and s[k] <= s[j]:
            k = i if s[k] < s[j] else k + 1
            j += 1
        while i <= k:
            out.append(s[i:i + j - k])
            i += j - k
    return out


def min_rotation(s: str) -> str:
    d = s + s
    best = 0
    i, n = 0, len(s)
    while i < n:
        j, k = i + 1, i
        while j < 2 * n and d[k] <= d[j]:
            k = i if d[k] < d[j] else k + 1
            j += 1
        while i <= k:
            if i < n:
                best = i
            i += j - k
    return d[best:best + n]


if __name__ == "__main__":
    assert lyndon_factors("banana") == ["b", "an", "an", "a"]
    assert "".join(lyndon_factors("abracadabra")) == "abracadabra"
    for w in ["cabab", "bca", "aaa", "dcba", "abab"]:
        assert min_rotation(w) == min(w[i:] + w[:i] for i in range(len(w))), w
    print(lyndon_factors("banana"), min_rotation("cabab"))
