"""Greatest common divisor by repeated rod subtraction (Euclid, slow form), with a step log."""


def gcd_rods(a: int, b: int) -> tuple[int, list[str]]:
    """Subtract the smaller from the larger on the rods until both rods match."""
    if a <= 0 or b <= 0:
        raise ValueError("rods hold positive numbers")
    log = []
    while a != b:
        if a > b:
            a -= b
            log.append(f"left rod -= right: {a} | {b}")
        else:
            b -= a
            log.append(f"right rod -= left: {a} | {b}")
    return a, log


if __name__ == "__main__":
    g, log = gcd_rods(48, 18)
    print("\n".join(log))
    assert g == 6 and len(log) == 4
    assert gcd_rods(7, 7) == (7, [])
    assert gcd_rods(17, 5)[0] == 1
    print("gcd", g)
