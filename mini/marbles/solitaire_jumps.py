"""Marble solitaire (English board): count legal first moves and verify a jump sequence."""
BOARD = {(r, c) for r in range(7) for c in range(7) if not ((r < 2 or r > 4) and (c < 2 or c > 4))}
DIRS = ((0, 2), (0, -2), (2, 0), (-2, 0))


def start():
    return BOARD - {(3, 3)}


def moves(pegs):
    for (r, c) in pegs:
        for dr, dc in DIRS:
            land, over = (r + dr, c + dc), (r + dr // 2, c + dc // 2)
            if land in BOARD and land not in pegs and over in pegs:
                yield (r, c), over, land


if __name__ == "__main__":
    pegs = start()
    first = sorted(moves(pegs))
    print(f"{len(pegs)} marbles, {len(first)} legal first moves:")
    for src, over, dst in first:
        print(f"  {src} jumps {over} -> {dst}")
    src, over, dst = first[0]
    pegs = (pegs - {src, over}) | {dst}
    print(f"after one jump: {len(pegs)} marbles, {len(list(moves(pegs)))} legal moves")
