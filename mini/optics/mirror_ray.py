"""ASCII ray diagram for a concave mirror (paraxial)."""


def mirror_image(f: float, do: float) -> float:
    if do == f:
        raise ValueError("object at focus")
    return 1 / (1 / f - 1 / do)


def plot(f: float = 10, do: float = 25, width: int = 61) -> str:
    di = mirror_image(f, do)
    row = [" "] * width
    c = width - 1
    for pos, ch in ((f, "F"), (2 * f, "C"), (do, "O"), (di, "I")):
        x = c - int(round(pos))
        if 0 <= x < width:
            row[x] = ch
    row[c] = "|"
    return "".join(row) + f"\n(f={f}, do={do}, di={di:.2f})"


if __name__ == "__main__":
    print(plot())
    print(plot(10, 5))
