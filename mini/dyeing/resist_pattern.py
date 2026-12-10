"""ASCII resist patterns: fold a cloth, bind it, and see which cells stay undyed."""


def accordion(width: int, height: int, fold_w: int = 3, bind_every: int = 2) -> list[str]:
    """Vertical accordion folds; every ``bind_every``-th fold is clamped and stays white."""
    rows = []
    for _ in range(height):
        row = "".join("." if (x // fold_w) % bind_every == 0 else "#" for x in range(width))
        rows.append(row)
    return rows


def bullseye(size: int, ring: int = 2) -> list[str]:
    """Concentric rings from binding a pinched centre (Chebyshev distance)."""
    c = size // 2
    return ["".join("#" if max(abs(x - c), abs(y - c)) // ring % 2 else "." for x in range(size))
            for y in range(size)]


if __name__ == "__main__":
    print("\n".join(accordion(24, 4)))
    print()
    print("\n".join(bullseye(13)))
