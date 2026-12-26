"""Opus Romano: a fan-shaped (staggered) pattern of tesserae printed in ASCII."""


def render(width: int = 48, rows: int = 12) -> str:
    out = []
    for r in range(rows):
        shift = (r % 3) * 2
        line = ""
        for x in range(width):
            line += "[]" if (x + shift) % 6 < 3 else "()"
        out.append(line[:width])
    return "\n".join(out)


if __name__ == "__main__":
    print(render())
