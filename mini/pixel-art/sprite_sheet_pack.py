"""Pack several equal-height text sprites side by side into one sprite sheet."""


def pack(sprites: list[list[str]], gap: int = 1) -> list[str]:
    h = max(len(s) for s in sprites)
    padded = []
    for s in sprites:
        w = max(len(r) for r in s)
        rows = [r.ljust(w, ".") for r in s] + ["." * w] * (h - len(s))
        padded.append(rows)
    spacer = "." * gap
    return [spacer.join(p[y] for p in padded) for y in range(h)]


if __name__ == "__main__":
    a = ["XX", "XX"]
    b = ["X.X", ".X.", "X.X"]
    print("\n".join(pack([a, b])))
