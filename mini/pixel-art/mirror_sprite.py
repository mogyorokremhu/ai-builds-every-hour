"""Mirror/rotate text sprites: horizontal flip, vertical flip, 90-degree rotation, symmetric fill."""


def flip_h(rows: list[str]) -> list[str]:
    return [r[::-1] for r in rows]


def flip_v(rows: list[str]) -> list[str]:
    return rows[::-1]


def rotate90(rows: list[str]) -> list[str]:
    """Rotate clockwise."""
    return ["".join(col) for col in zip(*rows[::-1])]


def make_symmetric(half: list[str]) -> list[str]:
    """Mirror the left half to build a full-width sprite."""
    return [r + r[::-1] for r in half]


if __name__ == "__main__":
    s = ["#..", "##.", "###"]
    assert flip_h(flip_h(s)) == s
    assert rotate90(rotate90(rotate90(rotate90(s)))) == s
    print("\n".join(make_symmetric(["..#", ".##", "###"])))
    print()
    print("\n".join(rotate90(s)))
