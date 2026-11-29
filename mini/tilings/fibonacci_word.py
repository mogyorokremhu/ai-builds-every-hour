"""Fibonacci word tiling: a 1-D aperiodic tiling by two tiles (L and S) with a built-in check."""


def fib_word(n: int) -> str:
    """Return the n-th Fibonacci word (S0='S', S1='L', Sk=S(k-1)+S(k-2))."""
    a, b = "S", "L"
    for _ in range(n):
        a, b = b, b + a
    return a


def substitution_word(n: int) -> str:
    """Same word via the substitution L->LS, S->L applied n times to 'L'."""
    w = "L"
    for _ in range(n):
        w = "".join("LS" if c == "L" else "L" for c in w)
    return w


if __name__ == "__main__":
    w = substitution_word(8)
    assert w.startswith(fib_word(8)[:30]) or fib_word(9).startswith(w[:30])
    assert "SS" not in w and "LLL" not in w
    phi = (1 + 5 ** 0.5) / 2
    assert abs(w.count("L") / w.count("S") - phi) < 0.01
    print(w[:60])
    print("L/S ratio ->", round(w.count("L") / w.count("S"), 4))
    print("ok")
