"""Count pieces standing on light vs dark squares for each side, from a FEN."""
import sys


def count(fen: str) -> dict[str, dict[str, int]]:
    """Return {'white': {'light': n, 'dark': n}, 'black': {...}}."""
    out = {"white": {"light": 0, "dark": 0}, "black": {"light": 0, "dark": 0}}
    for r, row in enumerate(fen.split()[0].split("/")):
        c = 0
        for ch in row:
            if ch.isdigit():
                c += int(ch)
                continue
            shade = "light" if (r + c) % 2 == 0 else "dark"
            out["white" if ch.isupper() else "black"][shade] += 1
            c += 1
    return out


if __name__ == "__main__":
    f = sys.argv[1] if len(sys.argv) > 1 else "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq - 0 1"
    for side, d in count(f).items():
        print(f"{side}: {d['light']} light, {d['dark']} dark")
