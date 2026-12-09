"""Group the 256 elementary CA rules into equivalence classes under mirror and 0/1 complement."""


def mirror(rule: int) -> int:
    """Rule obtained by swapping left and right neighbours."""
    out = 0
    for n in range(8):
        l, c, r = (n >> 2) & 1, (n >> 1) & 1, n & 1
        out |= ((rule >> (r * 4 + c * 2 + l)) & 1) << n
    return out


def complement(rule: int) -> int:
    """Rule obtained by swapping the roles of 0 and 1."""
    out = 0
    for n in range(8):
        src = 7 - n
        out |= (1 - ((rule >> src) & 1)) << n
    return out


def classes():
    seen, result = set(), []
    for r in range(256):
        if r in seen:
            continue
        group = {r, mirror(r), complement(r), mirror(complement(r))}
        seen |= group
        result.append(sorted(group))
    return result


if __name__ == "__main__":
    cl = classes()
    print(f"{len(cl)} classes")  # the well-known answer is 88
    assert len(cl) == 88
    for g in cl:
        if 30 in g or 110 in g:
            print(g)
