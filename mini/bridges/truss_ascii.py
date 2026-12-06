"""Draw a Warren truss in ASCII and count members/joints (m = 2j - 3 check)."""
from __future__ import annotations


def warren_truss(panels: int) -> list[str]:
    """Return ASCII art lines of a Warren truss with `panels` bottom panels."""
    top = "  " + "o" + "---o" * (panels - 1)
    bottom = "o" + "---o" * panels
    diag = [" "] * (4 * panels + 1)
    for k in range(panels):
        diag[4 * k + 1] = "/"
        diag[4 * k + 3] = "\\"
    return [top, "".join(diag).rstrip(), bottom]


def counts(panels: int) -> tuple[int, int]:
    """(joints, members) for a Warren truss with `panels` bottom panels."""
    bottom = panels + 1
    top = panels
    joints = bottom + top
    members = (bottom - 1) + (top - 1) + 2 * panels
    return joints, members


if __name__ == "__main__":
    for n in (2, 3, 5):
        j, m = counts(n)
        ok = "statically determinate" if m == 2 * j - 3 else "not minimal"
        print(f"panels={n}: joints={j}, members={m} ({ok})")
        print("\n".join(warren_truss(n)))
        print()
