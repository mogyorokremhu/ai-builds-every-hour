"""Brainfuck program statistics: instruction counts, loop depth, and balance check."""
import sys
from collections import Counter


def stats(src: str) -> dict:
    code = [c for c in src if c in "+-<>[].,"]
    depth = maxd = 0
    balanced = True
    for c in code:
        if c == "[":
            depth += 1
            maxd = max(maxd, depth)
        elif c == "]":
            depth -= 1
            if depth < 0:
                balanced = False
                depth = 0
    return {"length": len(code), "counts": dict(Counter(code)), "max_depth": maxd, "balanced": balanced and depth == 0}


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "++[>+++[>+<-]<-]>>."
    print(stats(text))
