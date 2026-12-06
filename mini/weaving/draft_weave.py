"""Weaving draft renderer: threading + tie-up + treadling -> cloth picture.

Usage: python draft_weave.py [twill|plain|satin|herringbone]
"""
import sys

PATTERNS = {
    # name: (threading shaft per warp thread, tie-up {treadle: set(shafts)}, treadling)
    "plain": ([1, 2] * 8, {1: {1}, 2: {2}}, [1, 2] * 8),
    "twill": ([1, 2, 3, 4] * 4, {1: {1, 2}, 2: {2, 3}, 3: {3, 4}, 4: {4, 1}}, [1, 2, 3, 4] * 4),
    "herringbone": ([1, 2, 3, 4, 3, 2] * 3,
                    {1: {1, 2}, 2: {2, 3}, 3: {3, 4}, 4: {4, 1}},
                    [1, 2, 3, 4, 3, 2] * 3),
    "satin": ([1, 2, 3, 4, 5] * 4, {1: {1}, 2: {3}, 3: {5}, 4: {2}, 5: {4}}, [1, 2, 3, 4, 5] * 4),
}


def cloth(threading: list[int], tieup: dict[int, set[int]], treadling: list[int]) -> list[str]:
    """Return rows; '#' = warp thread on top, '.' = weft on top."""
    rows = []
    for t in treadling:
        raised = tieup[t]
        rows.append("".join("#" if s in raised else "." for s in threading))
    return rows


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "twill"
    if name not in PATTERNS:
        raise SystemExit("unknown pattern; choose from " + ", ".join(PATTERNS))
    print(f"{name}:")
    print("\n".join(cloth(*PATTERNS[name])))


if __name__ == "__main__":
    main()
