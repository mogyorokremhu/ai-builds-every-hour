"""Count the distinct petals a pattern shows when folded through n mirrored sectors."""


def fold_angle(theta: float, sectors: int) -> float:
    """Fold an angle (degrees) into the first mirrored wedge [0, 180/sectors]."""
    wedge = 360 / sectors
    t = theta % wedge
    return wedge - t if t > wedge / 2 else t


if __name__ == "__main__":
    assert fold_angle(0, 6) == 0
    assert abs(fold_angle(50, 6) - 10) < 1e-9
    assert abs(fold_angle(10, 6) - fold_angle(50, 6)) < 1e-9
    seen = {round(fold_angle(a, 8), 6) for a in range(0, 360, 5)}
    print(f"{len(seen)} distinct folded angles for 8 sectors")
    print("ok")
