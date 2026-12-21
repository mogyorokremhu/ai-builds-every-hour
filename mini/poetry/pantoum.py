"""Pantoum builder: stanzas of 4 lines where lines 2 and 4 of each stanza become lines 1 and 3 of the next.

Give 8 seed lines (or use the defaults); the last stanza closes by reusing line 3 and line 1 of the poem.
Usage: python pantoum.py [stanzas]
"""
import sys

SEEDS = [
    "the lamp burns low", "rain keeps the window", "a train leaves late", "paper boats drift",
    "the road forgets us", "salt on the sill", "somewhere a bell", "morning stirs the tea",
]


def pantoum(lines: list[str], stanzas: int) -> list[list[str]]:
    """Return `stanzas` stanzas; needs 2 fresh lines per extra stanza, so seeds = 4 + 2*(stanzas-1) up to a cap."""
    need = 4 + 2 * (stanzas - 1)
    pool = (lines * (need // len(lines) + 1))[:need]
    out: list[list[str]] = []
    first = pool[:4]
    out.append(first)
    idx = 4
    for _ in range(stanzas - 1):
        prev = out[-1]
        out.append([prev[1], pool[idx], prev[3], pool[idx + 1]])
        idx += 2
    # Final stanza closure: swap the last stanza's lines 2 and 4 for the poem's lines 3 and 1.
    out[-1][1], out[-1][3] = first[2], first[0]
    return out


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for i, st in enumerate(pantoum(SEEDS, max(2, n)), 1):
        print(f"-- stanza {i}")
        print("\n".join(st))


if __name__ == "__main__":
    main()
