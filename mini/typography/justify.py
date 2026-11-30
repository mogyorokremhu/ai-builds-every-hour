"""Text alignment: left, right, center and full justification at a given width."""
import sys

SAMPLE = ("The quick brown fox jumps over the lazy dog while the cat watches "
          "from the warm windowsill and plans a very quiet afternoon.")


def wrap(text: str, width: int) -> list[str]:
    """Greedy word wrap into lines of at most `width` characters."""
    lines, cur = [], []
    for word in text.split():
        if cur and sum(map(len, cur)) + len(cur) + len(word) > width:
            lines.append(cur)
            cur = []
        cur.append(word)
    if cur:
        lines.append(cur)
    return lines


def full_line(words: list[str], width: int) -> str:
    """Spread extra spaces as evenly as possible (extra goes to the left gaps)."""
    if len(words) == 1:
        return words[0]
    gaps = len(words) - 1
    spaces = width - sum(map(len, words))
    base, extra = divmod(spaces, gaps)
    out = ""
    for i, w in enumerate(words[:-1]):
        out += w + " " * (base + (1 if i < extra else 0))
    return out + words[-1]


def align(text: str, width: int, mode: str = "left") -> list[str]:
    lines = wrap(text, width)
    out = []
    for n, words in enumerate(lines):
        s = " ".join(words)
        if mode == "right":
            s = s.rjust(width)
        elif mode == "center":
            s = s.center(width).rstrip()
        elif mode == "full" and n < len(lines) - 1:
            s = full_line(words, width)
        out.append(s)
    return out


def main() -> None:
    width = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    for mode in ("left", "right", "center", "full"):
        print(f"--- {mode} ({width}) ---")
        print("\n".join(align(SAMPLE, width, mode)))


if __name__ == "__main__":
    main()
