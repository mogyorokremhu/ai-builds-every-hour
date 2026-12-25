"""Count branches, leaves and branching order of bracketed L-system plants per generation."""
from expand import expand

PLANTS = {
    "plant": ("X", {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"}),
    "bush": ("F", {"F": "FF-[-F+F+F]+[+F-F-F]"}),
    "weed": ("X", {"X": "F[+X]F[-X]+X", "F": "FF"}),
}


def stats(s: str) -> dict[str, int]:
    """Branch count ('[' occurrences), max bracket depth and terminal tips (branches with no sub-branch)."""
    depth = max_depth = branches = 0
    has_child: list[bool] = []
    tips = 0
    for c in s:
        if c == "[":
            branches += 1
            depth += 1
            max_depth = max(max_depth, depth)
            if has_child:
                has_child[-1] = True
            has_child.append(False)
        elif c == "]":
            depth -= 1
            if not has_child.pop():
                tips += 1
    if depth != 0:
        raise ValueError("unbalanced brackets")
    return {"branches": branches, "max_depth": max_depth, "tips": tips, "segments": s.count("F")}


def main() -> None:
    for name, (axiom, rules) in PLANTS.items():
        print(f"== {name} ==")
        print(f"{'gen':>3} {'branches':>9} {'depth':>6} {'tips':>6} {'segments':>9}")
        for g in range(6):
            st = stats(expand(axiom, rules, g))
            print(f"{g:>3} {st['branches']:>9} {st['max_depth']:>6} {st['tips']:>6} {st['segments']:>9}")


if __name__ == "__main__":
    main()
