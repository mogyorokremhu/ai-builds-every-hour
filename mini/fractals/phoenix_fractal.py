"""Phoenix fractal (Julia-like with memory of the previous iterate), ASCII."""
SHADES = " .:-=+*#%@"


def render(w: int = 70, h: int = 30, c: complex = 0.5667 + 0j, p: complex = -0.5 + 0j, limit: int = 40) -> str:
    rows = []
    for j in range(h):
        y = 1.5 - 3.0 * j / (h - 1)
        row = ""
        for i in range(w):
            x = -2.0 + 4.0 * i / (w - 1)
            z, prev = complex(x, y), 0j
            n = limit
            for k in range(limit):
                z, prev = z * z + c + p * prev, z
                if abs(z) > 2:
                    n = k
                    break
            row += SHADES[min(len(SHADES) - 1, n * len(SHADES) // (limit + 1))]
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    print(render())
