"""Opus vermiculatum helper: pick the closest tile colours to blend a target colour."""
from itertools import combinations_with_replacement

TILES = {"white": (245, 245, 240), "ochre": (204, 153, 51), "terracotta": (190, 90, 60),
         "teal": (40, 120, 120), "navy": (25, 40, 90), "black": (20, 20, 20), "gold": (212, 175, 55)}


def mix(names: tuple[str, ...]) -> tuple[float, float, float]:
    cs = [TILES[n] for n in names]
    return tuple(sum(c[i] for c in cs) / len(cs) for i in range(3))  # type: ignore[return-value]


def best_blend(target: tuple[int, int, int], size: int = 3) -> tuple[tuple[str, ...], float]:
    """Best multiset of ``size`` tiles whose average colour is nearest ``target``."""
    best = None
    for combo in combinations_with_replacement(sorted(TILES), size):
        m = mix(combo)
        d = sum((m[i] - target[i]) ** 2 for i in range(3)) ** 0.5
        if best is None or d < best[1]:
            best = (combo, d)
    assert best
    return best


if __name__ == "__main__":
    for name, rgb in {"sand": (225, 200, 150), "sea": (60, 130, 150), "rust": (150, 80, 50)}.items():
        combo, d = best_blend(rgb)
        print(f"{name}: {', '.join(combo)} (error {d:.1f})")
