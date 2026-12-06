"""Count the 17 wallpaper groups by lattice type and check Euler-style orbifold cost."""

GROUPS = {
    "oblique": ["p1", "p2"],
    "rectangular": ["pm", "pg", "cm", "pmm", "pmg", "pgg", "cmm"],
    "square": ["p4", "p4m", "p4g"],
    "hexagonal": ["p3", "p3m1", "p31m", "p6", "p6m"],
}

# Conway orbifold notation
ORBIFOLD = {
    "p1": "o", "p2": "2222", "pm": "**", "pg": "xx", "cm": "*x", "pmm": "*2222",
    "pmg": "22*", "pgg": "22x", "cmm": "2*22", "p4": "442", "p4m": "*442",
    "p4g": "4*2", "p3": "333", "p3m1": "*333", "p31m": "3*3", "p6": "632", "p6m": "*632",
}


def cost(sym: str) -> float:
    """Conway cost: o=2, digits n after a star: (n-1)/(2n), before: (n-1)/n, * and x = 1."""
    total, star = 0.0, False
    for ch in sym:
        if ch == "o":
            total += 2
        elif ch in "*x":
            total += 1
            star = star or ch == "*"
        else:
            n = int(ch)
            total += (n - 1) / (2 * n) if star else (n - 1) / n
    return total


if __name__ == "__main__":
    allg = [g for gs in GROUPS.values() for g in gs]
    assert len(allg) == 17 == len(set(allg))
    assert set(allg) == set(ORBIFOLD)
    for g, s in ORBIFOLD.items():
        assert abs(cost(s) - 2) < 1e-9, (g, s, cost(s))  # every wallpaper group costs 2
    print({k: len(v) for k, v in GROUPS.items()})
    print("ok")
