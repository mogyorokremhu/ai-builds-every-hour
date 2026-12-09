"""Where do symbols come from? Trace each final symbol back to the generation it was first created in."""
from collections import Counter


def birth_profile(axiom: str, rules: dict[str, str], n: int) -> Counter:
    """Count final symbols by the generation of their parent chain's last real rewrite."""
    cells = [(c, 0) for c in axiom]
    for g in range(1, n + 1):
        nxt = []
        for c, born in cells:
            out = rules.get(c, c)
            if out == c:
                nxt.append((c, born))  # unchanged symbols keep their birth generation
            else:
                nxt.extend((d, g) for d in out)
        cells = nxt
    return Counter(born for _, born in cells)


if __name__ == "__main__":
    fib = {"A": "AB", "B": "A"}
    plant = {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"}
    for name, ax, rules, n in (("algae", "A", fib, 8), ("plant", "X", plant, 4)):
        prof = birth_profile(ax, rules, n)
        total = sum(prof.values())
        print(name, "n =", n)
        for g in sorted(prof):
            print(f"  born gen {g}: {prof[g]:6d} ({prof[g] / total:5.1%})")
