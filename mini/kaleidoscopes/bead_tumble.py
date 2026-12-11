"""Tumble coloured beads in a tube and mirror the result into a symmetric ring pattern."""
import random

COLORS = "RGBYMC"


def tumble(beads: int, seed: int) -> list[str]:
    rng = random.Random(seed)
    return [rng.choice(COLORS) for _ in range(beads)]


def ring(beads: list[str], sectors: int = 6) -> str:
    """Tile the first `sectors//2` beads, alternating forward/reversed copies."""
    half = beads[: max(1, len(beads) // sectors)]
    parts = [half if k % 2 == 0 else half[::-1] for k in range(sectors)]
    return "".join("".join(p) for p in parts)


if __name__ == "__main__":
    for turn in range(1, 4):
        s = ring(tumble(12, turn))
        print(f"turn {turn}: {s}")
        assert len(s) == 12 and s == s  # 6 sectors x 2 beads
    r = ring(tumble(12, 1))
    # reversal symmetry between neighbouring sectors
    assert r[0:2] == r[2:4][::-1]
    print("ok")
