"""Statistics for a crossword grid: block count, fill percentage, longest entry, average entry length."""
GRID = ["..#...", "...#..", "#.....", "..#...", "...#.."]


def entries(rows: list[str]) -> list[int]:
    lens = []
    lines = list(rows) + ["".join(col) for col in zip(*rows)]
    for line in lines:
        for run in line.split("#"):
            if len(run) > 1:
                lens.append(len(run))
    return lens


def stats(rows: list[str]) -> dict:
    cells = sum(len(r) for r in rows)
    blocks = sum(r.count("#") for r in rows)
    e = entries(rows)
    return {"cells": cells, "blocks": blocks, "block_pct": round(100 * blocks / cells, 1),
            "entries": len(e), "longest": max(e), "average": round(sum(e) / len(e), 2)}


if __name__ == "__main__":
    for k, v in stats(GRID).items():
        print(f"{k}: {v}")
