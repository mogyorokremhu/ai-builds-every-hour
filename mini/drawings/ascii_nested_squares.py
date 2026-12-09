"""Concentric squares drawn with alternating characters."""


def render(size: int = 21) -> str:
    chars = "#+:."
    out = []
    for y in range(size):
        row = ""
        for x in range(size * 2):
            d = max(abs(x / 2 - size / 2 + 0.25), abs(y - size // 2))
            row += chars[int(d) % len(chars)]
        out.append(row)
    return "\n".join(out)


if __name__ == "__main__":
    print(render())
