"""Estimate an integer cube root on the abacus: the first digit comes from a cube table."""
CUBES = {d: d ** 3 for d in range(10)}


def cube_root_floor(n: int) -> int:
    """Largest r with r**3 <= n, found digit by digit like a rod-by-rod search."""
    r = 0
    digits = len(str(n))
    for place in range((digits - 1) // 3, -1, -1):
        step = 10 ** place
        for d in range(9, -1, -1):
            if (r + d * step) ** 3 <= n:
                r += d * step
                break
    return r


if __name__ == "__main__":
    for n in (27, 1000, 12345, 999999):
        print(n, "->", cube_root_floor(n))
