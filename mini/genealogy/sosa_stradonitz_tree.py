"""Print an ASCII ancestor tree from Sosa-Stradonitz numbers (1 = subject, 2n father, 2n+1 mother)."""


def render(names: dict[int, str], depth: int = 3) -> str:
    lines: list[str] = []

    def walk(n: int, level: int) -> None:
        if level > depth:
            return
        # mother's branch printed above, father's below, so the tree reads left to right
        walk(2 * n + 1, level + 1)
        lines.append("    " * level + f"{n}: {names.get(n, '?')}")
        walk(2 * n, level + 1)

    walk(1, 0)
    return "\n".join(lines)


if __name__ == "__main__":
    sample = {1: "Ada", 2: "Bela", 3: "Cora", 4: "Dezso", 5: "Edit", 6: "Ferenc", 7: "Gizi"}
    print(render(sample, 2))
