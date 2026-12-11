"""Draw simple ordinaries (fess, pale, bend, chief, cross, saltire) on a shield as ASCII."""
import sys

W, H = 21, 11


def shield(ordinary: str) -> list[str]:
    rows = []
    for y in range(H):
        half = W // 2 - max(0, y - H // 2) * 2
        row = []
        for x in range(W):
            dx = x - W // 2
            if abs(dx) > half:
                row.append(" ")
                continue
            hit = {
                "fess": abs(y - H // 2) <= 1,
                "pale": abs(dx) <= 2,
                "bend": abs(dx - (y - H // 2) * 2) <= 2,
                "chief": y <= 2,
                "cross": abs(dx) <= 2 or abs(y - 3) <= 1,
                "saltire": abs(abs(dx) - (y - H // 2 + 5)) <= 1 and y < H - 1,
            }.get(ordinary)
            if hit is None:
                raise SystemExit(f"unknown ordinary {ordinary!r}")
            row.append("#" if hit else ".")
        rows.append("".join(row).rstrip())
    return rows


if __name__ == "__main__":
    for name in sys.argv[1:] or ["fess", "pale", "bend", "chief", "cross", "saltire"]:
        print(name)
        print("\n".join(shield(name)), "\n")
