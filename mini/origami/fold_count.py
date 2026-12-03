"""Thickness after n folds, and the folds needed to reach the moon."""


def thickness(n: int, sheet_mm: float = 0.1) -> float:
    return sheet_mm * 2 ** n


def folds_to_reach(distance_mm: float, sheet_mm: float = 0.1) -> int:
    n = 0
    while thickness(n, sheet_mm) < distance_mm:
        n += 1
    return n


if __name__ == "__main__":
    for n in (1, 7, 20, 42):
        print("%2d folds: %.3f m" % (n, thickness(n) / 1000))
    print("moon (384400 km):", folds_to_reach(384_400e6), "folds")
