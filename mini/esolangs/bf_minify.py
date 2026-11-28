"""Brainfuck minifier: strips non-command characters and cancels adjacent opposites.
Usage: python bf_minify.py [file]; runs a demo without args."""
import sys

CANCEL = {"+-", "-+", "<>", "><"}


def minify(src: str) -> str:
    """Keep only BF commands and cancel adjacent +- / -+ / <> / >< pairs."""
    out: list[str] = []
    for ch in src:
        if ch not in "+-<>[].,":
            continue
        if out and (out[-1] + ch) in CANCEL:
            out.pop()
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    text = open(sys.argv[1]).read() if len(sys.argv) > 1 else "++ - + [> <> >+ -] hello . world"
    result = minify(text)
    print(f"{len(text)} -> {len(result)} chars")
    print(result)
