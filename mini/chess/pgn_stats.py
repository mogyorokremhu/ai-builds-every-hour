"""Count moves, captures, checks and castles in PGN movetext.
Usage: python pgn_stats.py "1. e4 e5 2. Nf3 Nc6 3. Bxc6 dxc6 4. O-O Bg4+" """
import re
import sys

SAMPLE = "1. e4 e5 2. Nf3 Nc6 3. Bb5 a6 4. Bxc6 dxc6 5. O-O Bg4 6. h3 Bxf3 7. Qxf3 Qd7+ 1-0"


def stats(text: str) -> dict[str, int]:
    text = re.sub(r"\{[^}]*\}|\([^)]*\)", " ", text)
    tokens = [t for t in text.split() if not re.match(r"^\d+\.+$", t) and t not in ("1-0", "0-1", "1/2-1/2", "*")]
    return {
        "plies": len(tokens),
        "captures": sum("x" in t for t in tokens),
        "checks": sum(t.rstrip("!?").endswith("+") for t in tokens),
        "mates": sum(t.rstrip("!?").endswith("#") for t in tokens),
        "castles": sum(t.startswith(("O-O", "0-0")) for t in tokens),
        "promotions": sum("=" in t for t in tokens),
    }


if __name__ == "__main__":
    for k, v in stats(sys.argv[1] if len(sys.argv) > 1 else SAMPLE).items():
        print(f"{k:11} {v}")
