"""Find doubled and isolated pawns from a FEN. Usage: python pawn_structure.py ["FEN"]"""
import sys

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"


def pawn_files(fen: str, pawn: str) -> list[int]:
    """Return the file index (0=a) of every pawn of the given letter."""
    files = []
    for rank in fen.split()[0].split("/"):
        f = 0
        for ch in rank:
            if ch.isdigit():
                f += int(ch)
            else:
                if ch == pawn:
                    files.append(f)
                f += 1
    return files


def analyse(fen: str, pawn: str) -> dict[str, list[str]]:
    files = pawn_files(fen, pawn)
    occupied = set(files)
    doubled = sorted({f for f in files if files.count(f) > 1})
    isolated = sorted(f for f in occupied if f - 1 not in occupied and f + 1 not in occupied)
    name = lambda fs: [chr(97 + f) for f in fs]
    return {"doubled": name(doubled), "isolated": name(isolated)}


if __name__ == "__main__":
    fen = sys.argv[1] if len(sys.argv) > 1 else START
    for side, p in (("White", "P"), ("Black", "p")):
        r = analyse(fen, p)
        print(f"{side}: doubled={r['doubled'] or '-'} isolated={r['isolated'] or '-'}")
