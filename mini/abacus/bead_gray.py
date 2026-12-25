"""Gray-code counting on one rod: each step moves exactly one bead (rod of 4 earth beads)."""


def gray(n: int) -> int:
    return n ^ (n >> 1)


def rod_states(bits: int = 4) -> list[str]:
    """Bead patterns for 0..2**bits-1; 'o' is a bead pushed to the bar."""
    return ["".join("o" if gray(i) >> b & 1 else "." for b in range(bits)) for i in range(2 ** bits)]


if __name__ == "__main__":
    prev = None
    for i, s in enumerate(rod_states()):
        moved = "" if prev is None else sum(a != b for a, b in zip(prev, s))
        print(f"{i:2} {s} moves={moved}")
        prev = s
