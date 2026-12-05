"""Ground-state electron configurations by the Aufbau (Madelung) rule.

    python electron_config.py 26        # Fe
Known exceptions (Cr, Cu, Mo, Ag, Au, ...) are applied from a small table.
"""
import sys

ORDER = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d", "5p",
         "6s", "4f", "5d", "6p", "7s", "5f", "6d", "7p"]
CAP = {"s": 2, "p": 6, "d": 10, "f": 14}
EXCEPTIONS = {
    24: {"4s": 1, "3d": 5}, 29: {"4s": 1, "3d": 10},
    42: {"5s": 1, "4d": 5}, 47: {"5s": 1, "4d": 10},
    79: {"6s": 1, "5d": 10},
}


def config(z: int) -> dict[str, int]:
    """Return occupancy per subshell for atomic number z."""
    left, occ = z, {}
    for sub in ORDER:
        if left <= 0:
            break
        n = min(left, CAP[sub[-1]])
        occ[sub] = n
        left -= n
    occ.update(EXCEPTIONS.get(z, {}))
    return occ


def noble_core(z: int) -> tuple[str, int]:
    """Largest noble gas with atomic number below z (symbol, Z)."""
    best = ("", 0)
    for sym, nz in (("He", 2), ("Ne", 10), ("Ar", 18), ("Kr", 36), ("Xe", 54), ("Rn", 86)):
        if nz < z:
            best = (sym, nz)
    return best


def format_config(z: int, short: bool = False) -> str:
    occ = config(z)
    skip = set()
    prefix = ""
    if short:
        sym, nz = noble_core(z)
        if sym:
            skip = set(config(nz))
            prefix = f"[{sym}] "
    parts = [f"{s}{occ[s]}" for s in sorted(occ, key=lambda s: (int(s[0]), "spdf".index(s[1])))
             if s not in skip]
    return prefix + " ".join(parts)


def unpaired(z: int) -> int:
    """Unpaired electrons via Hund's rule in the partially filled subshell."""
    total = 0
    for sub, n in config(z).items():
        orbitals = CAP[sub[-1]] // 2
        total += n if n <= orbitals else 2 * orbitals - n
    return total


if __name__ == "__main__":
    z = int(sys.argv[1]) if len(sys.argv) > 1 else 26
    print(format_config(z))
    print(format_config(z, short=True))
    print("unpaired electrons:", unpaired(z))
