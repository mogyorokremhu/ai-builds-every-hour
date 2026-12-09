"""Check whether a string could be a generation of a given D0L system (reverse-parse one step)."""
from expand import expand


def parses(target: str, rules: dict[str, str], axiom: str, max_steps: int = 20) -> int | None:
    """Return n such that expand(axiom, rules, n) == target, searching by reverse rewriting."""
    # Try forward growth; D0L strings are deterministic, so compare each generation.
    s = axiom
    for n in range(max_steps + 1):
        if s == target:
            return n
        if len(s) > len(target) * 2 + 10:
            return None
        s = "".join(rules.get(c, c) for c in s)
    return None


if __name__ == "__main__":
    rules = {"A": "AB", "B": "A"}
    for n in (0, 3, 6):
        t = expand("A", rules, n)
        print(f"gen {n}: {t} -> parsed as generation {parses(t, rules, 'A')}")
    print("garbage 'ABBA' ->", parses("ABBA", rules, "A"))
