"""Apical-bud simulation: only buds (X) divide; count internodes, buds and branches per generation."""


def step(state: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Rewrite: bud 'a' -> internode, new side bud 'b' and apex 'a'; side bud matures after 2 steps."""
    out = []
    for kind, age in state:
        if kind == "a":
            out += [("i", 0), ("b", 0), ("a", 0)]
        elif kind == "b":
            out.append(("a", 0) if age >= 1 else ("b", age + 1))
        else:
            out.append((kind, age))
    return out


if __name__ == "__main__":
    s = [("a", 0)]
    print("gen  internodes  apices  sleeping-buds")
    for g in range(9):
        c = {k: sum(1 for x, _ in s if x == k) for k in "iab"}
        print(f"{g:3d}  {c['i']:10d}  {c['a']:6d}  {c['b']:13d}")
        s = step(s)
