"""Ahnentafel numbering: person n has father 2n and mother 2n+1."""


def father(n: int) -> int:
    return 2 * n


def mother(n: int) -> int:
    return 2 * n + 1


def generation(n: int) -> int:
    """Generation 0 is the subject (n=1)."""
    return n.bit_length() - 1


def relation(n: int) -> str:
    """Describe ancestor number n in words, e.g. 6 -> 'mother's father'."""
    if n == 1:
        return "self"
    path = []
    while n > 1:
        path.append("mother" if n % 2 else "father")
        n //= 2
    path.reverse()
    return "'s ".join(path)


def descendant_of(n: int) -> int:
    """The child through whom ancestor n connects (n // 2)."""
    return n // 2


if __name__ == "__main__":
    for n in range(1, 16):
        print(f"{n:>2}  gen {generation(n)}  {relation(n)}")
    print("ancestors in generation 10:", 2 ** 10)
