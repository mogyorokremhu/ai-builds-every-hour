"""Burrows-Wheeler transform and its inverse."""


def bwt(s: str, end: str = "$") -> str:
    s += end
    rots = sorted(s[i:] + s[:i] for i in range(len(s)))
    return "".join(r[-1] for r in rots)


def inverse_bwt(t: str, end: str = "$") -> str:
    table = [""] * len(t)
    for _ in t:
        table = sorted(c + row for c, row in zip(t, table))
    return next(r for r in table if r.endswith(end))[:-1]


if __name__ == "__main__":
    t = bwt("banana")
    print(t)
    assert t == "annb$aa"
    assert inverse_bwt(t) == "banana"
