"""List passed pawns for each side from a FEN string."""
import sys

def pawns(fen: str):
    w, b = [], []
    for r, row in enumerate(fen.split()[0].split("/")):
        c = 0
        for ch in row:
            if ch.isdigit():
                c += int(ch)
                continue
            if ch == "P": w.append((c, 8 - r))
            elif ch == "p": b.append((c, 8 - r))
            c += 1
    return w, b

def passed(mine, theirs, white: bool):
    out = []
    for f, rank in mine:
        blockers = [1 for tf, tr in theirs if abs(tf - f) <= 1 and (tr > rank if white else tr < rank)]
        if not blockers:
            out.append("abcdefgh"[f] + str(rank))
    return sorted(out)

def main(fen: str) -> None:
    w, b = pawns(fen)
    print("white passed:", passed(w, b, True) or "none")
    print("black passed:", passed(b, w, False) or "none")

if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "8/5k2/8/3P4/8/2p5/8/4K3 w - - 0 1")
