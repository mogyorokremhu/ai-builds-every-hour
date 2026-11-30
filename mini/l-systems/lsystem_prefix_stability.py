"""How much of generation n is a prefix of generation n+1? (only for rules where F -> F...)"""


def expand(axiom: str, rules: dict, n: int) -> str:
    s = axiom
    for _ in range(n):
        s = "".join(rules.get(c, c) for c in s)
    return s


def common_prefix(a: str, b: str) -> int:
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return i


if __name__ == "__main__":
    systems = {
        "algae (A->AB)": ("A", {"A": "AB", "B": "A"}),
        "koch": ("F", {"F": "F+F-F-F+F"}),
        "thue-morse": ("a", {"a": "ab", "b": "ba"}),
        "plant": ("X", {"X": "F[+X][-X]FX", "F": "FF"}),
    }
    for name, (axiom, rules) in systems.items():
        row = []
        for n in range(1, 7):
            a, b = expand(axiom, rules, n), expand(axiom, rules, n + 1)
            row.append(f"{common_prefix(a, b) / len(a):.2f}")
        print(f"{name:14s} prefix fraction gen1..6: {' '.join(row)}")
