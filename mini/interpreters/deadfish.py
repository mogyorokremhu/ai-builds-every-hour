"""Deadfish interpreter: i increments, d decrements, s squares, o outputs the accumulator.

The accumulator wraps back to 0 when it reaches -1 or 256 (the classic quirk).
"""
import sys


def run(program: str) -> list[int]:
    acc, out = 0, []
    for ch in program:
        if ch == "i":
            acc += 1
        elif ch == "d":
            acc -= 1
        elif ch == "s":
            acc *= acc
        elif ch == "o":
            out.append(acc)
        if acc in (-1, 256):
            acc = 0
    return out


if __name__ == "__main__":
    prog = sys.argv[1] if len(sys.argv) > 1 else "iiisiiiiiioiiiiiiiiio"
    print(run(prog))
    print(run("iiissso"))  # 3 -> 9 -> 81 -> 6561 (only exactly 256 or -1 wraps)
