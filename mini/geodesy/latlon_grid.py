"""Print a tiny ASCII world map and mark cities, using an equirectangular projection."""

CITIES = {"B": (47.5, 19.0), "N": (40.7, -74.0), "T": (35.7, 139.7), "S": (-33.9, 151.2), "R": (-22.9, -43.2), "C": (-33.9, 18.4)}


def project(lat: float, lon: float, w: int = 72, h: int = 18) -> tuple[int, int]:
    x = int((lon + 180) / 360 * (w - 1))
    y = int((90 - lat) / 180 * (h - 1))
    return x, y


def render(w: int = 72, h: int = 18) -> str:
    grid = [["." if (x % 6 == 0 or y % 3 == 0) and False else " " for x in range(w)] for y in range(h)]
    for y in range(h):
        grid[y][w // 2] = "|"
    for x in range(w):
        grid[h // 2][x] = "-"
    for ch, (la, lo) in CITIES.items():
        x, y = project(la, lo, w, h)
        grid[y][x] = ch
    return "\n".join("".join(r) for r in grid)


if __name__ == "__main__":
    print(render())
    print("B=Budapest N=New York T=Tokyo S=Sydney R=Rio C=Cape Town")
